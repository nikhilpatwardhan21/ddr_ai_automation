import os
from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.tools import tool
import pdfplumber

# 🚨 THE MAGIC FIX: Monkey-patch CrewAI's caching bug at runtime
import crewai.llms.cache as _crewai_cache
_crewai_cache.mark_cache_breakpoint = lambda msg: msg # Prevents the bad injection

# 1. Define a 100% free, local PDF reader tool using pdfplumber
@tool("Extract PDF Content")
def extract_pdf_content(pdf_path: str) -> str:
    """Extracts all raw text content from a given PDF file path."""
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text if text.strip() else "The PDF is empty or contains only unscannable images."
    except Exception as e:
        return f"Error reading PDF file: {str(e)}"

# 2. Use CrewAI's native LLM class configured for Groq's newest model
free_llm = LLM(
    model="groq/llama-3.3-70b-versatile", # <-- UPDATE THIS LINE
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.5
)

@CrewBase
class DDRAutomationCrew():
    """DDR Automation Technical Site Diagnostic Report Crew"""

    agents_config = '../config/agents.yaml'
    tasks_config = '../config/tasks.yaml'

    @agent
    def document_processing_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config['document_processing_specialist'],
            tools=[extract_pdf_content], 
            llm=free_llm, 
            verbose=True
        )

    @agent
    def technical_auditor_correlator(self) -> Agent:
        return Agent(
            config=self.agents_config['technical_auditor_correlator'],
            llm=free_llm,
            verbose=True
        )

    @agent
    def senior_diagnostic_reporting_expert(self) -> Agent:
        return Agent(
            config=self.agents_config['senior_diagnostic_reporting_expert'],
            llm=free_llm,
            verbose=True
        )

    @task
    def process_reports_task(self) -> Task:
        return Task(
            config=self.tasks_config['process_reports_task'],
        )

    @task
    def analyze_correlate_task(self) -> Task:
        return Task(
            config=self.tasks_config['analyze_correlate_task'],
        )

    @task
    def generate_report_task(self) -> Task:
        return Task(
            config=self.tasks_config['generate_report_task'],
            output_file='Final_DDR_Report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the DDR Automation crew"""
        return Crew(
            agents=self.agents, 
            tasks=self.tasks, 
            process=Process.sequential, 
            verbose=True,
        )


