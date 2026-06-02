

import os
from dotenv import load_dotenv

load_dotenv()

from langtrace_python_sdk import langtrace
langtrace.init(api_key=os.getenv("LANGTRACE_API_KEY"))

from memory_three_tasks.crew import MemoryThreeTasksCrew



def run():
    """
    One agent, three tasks, one kickoff.
    Task 1 gets raw inputs; Tasks 2 and 3 receive auto-injected memory in their prompts.
    """
    load_dotenv()

    client_data = {
        'client_name': 'Priya Sharma',
        'age': 35,
        'salary': 150000,
        'expenses': 80000,
        'savings': 500000,
        'home_loan': 2500000,
        'retirement_age': 60,
        'risk_preference': 'conservative',
        'dependents': 2,
    }

    print("=" * 60)
    print("Run: intake → tax planning → retirement planning")
    print("Verify Tasks 2 & 3 use correct client numbers (₹70,000 surplus, etc.)")
    print("Tip: inspect the LLM prompt in Langtrace to see auto-injected memory")
    print("=" * 60)

    result = MemoryThreeTasksCrew().crew().kickoff(inputs=client_data)
    print("\n--- Final output ---")
    print(result.raw)