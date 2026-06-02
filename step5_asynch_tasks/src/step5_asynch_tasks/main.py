"""
Financial Advisor CrewAI Application Entry Point
==============================================
Orchestrates the complete financial advisory workflow with
error handling and customer input processing.
"""

import sys
import warnings
from step5_asynch_tasks.crew import FinancialAdvisorCrew

# Suppress specific warnings for cleaner output
warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Main execution function for the Financial Advisor Crew.
    
    Features:
    - Error handling
    - Customer input processing
    - Graceful failure handling
    """
    try:
        print("🚀 Starting Financial Advisor Crew execution")
        print("👤 Processing customer ID: 1")
        
        # Initialize and run the crew
        crew_instance = FinancialAdvisorCrew()
        result = crew_instance.crew().kickoff(inputs={"customer_id": 1})
        
        print("✅ Financial advisory process completed successfully")
        return result
        
    except Exception as e:
        print(f"❌ Error occurred during crew execution: {e}")
        print(f"🔧 Error type: {type(e).__name__}")
        raise Exception(f"An error occurred while running the crew: {e}")


if __name__ == "__main__":
    """Direct execution entry point."""
    try:
        result = run()
        print("🎉 Financial advisory crew execution completed!")
    except Exception as e:
        print(f"💥 Application failed: {e}")
        sys.exit(1)