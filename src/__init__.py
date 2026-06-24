from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import FileReadTool, PDFSearchTool

# Initialize the tools assigned to the first agent
file_read_tool = FileReadTool()
pdf_search_tool = PDFSearchTool()

@CrewBase
class DDRAutomationCrew():
    """DDR Automation Technical Site Diagnostic Report Crew"""

    # Tell the script where to find the configurations
    agents_config = '../config/agents.yaml'
    tasks_config = '../config/tasks.yaml'

    @agent
    def document_processing_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config['document_processing_specialist'],
            tools=[file_read_tool, pdf_search_tool], 
            verbose=True
        )

    @agent
    def technical_auditor_correlator(self) -> Agent:
        return Agent(
            config=self.agents_config['technical_auditor_correlator'],
            verbose=True
        )

    @agent
    def senior_diagnostic_reporting_expert(self) -> Agent:
        return Agent(
            config=self.agents_config['senior_diagnostic_reporting_expert'],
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
            output_file='Final_DDR_Report.md' # Saves the final output to this file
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