import sys
import warnings
from step3_customtoolusage.crew import FinancialAdvisorCrew

# Suppress specific warnings for cleaner output
warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    try:
        FinancialAdvisorCrew().crew().kickoff(inputs={"customer_id": 1})
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")