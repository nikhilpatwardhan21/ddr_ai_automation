import os
import sys
from dotenv import load_dotenv

# 🚨 FIX: Load the environment variables BEFORE importing the crew
load_dotenv()

from ddr_crew import DDRAutomationCrew

def run():
    # Pass the variables required by Task 1
    inputs = {
        'inspection_report_path': './raw_inspection_report.pdf',
        'thermal_report_path': './raw_thermal_report.pdf'
    }
    
    print("🚀 Starting DDR Automation Workflow...")
    
    try:
        # Kick off the crew with the inputs
        DDRAutomationCrew().crew().kickoff(inputs=inputs)
        print("✅ Workflow complete! Check Final_DDR_Report.md for the output.")
    except Exception as e:
        print(f"❌ Error during execution: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run()