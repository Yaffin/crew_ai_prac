"""
Financial Advisor Crew Implementation
====================================
A comprehensive CrewAI implementation featuring:
- Multi-agent financial advisory system
- Asynchronous task execution
- Custom callbacks for task monitoring
- Tool integration for data access
"""

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool

# Import custom modules
from step5_asynch_tasks.tools.custom_tool import CustomerInfoTool
from step5_asynch_tasks.utils.callbacks import create_task_callback

import warnings

# Suppress deprecation warnings for cleaner output
warnings.filterwarnings("ignore", category=DeprecationWarning)


@CrewBase
class FinancialAdvisorCrew:
    """
    Financial Advisor Crew for comprehensive financial planning.
    
    Features:
    - Multi-agent collaboration
    - Asynchronous task execution
    - Custom tool integration
    """

    def __init__(self):
        """Initialize tools used by the crew."""
        self.search_tool = SerperDevTool()
        self.customer_tool = CustomerInfoTool()

    # Agent Definitions
    # =================

    @agent
    def financial_advisor(self) -> Agent:
        """Primary financial advisor agent."""
        return Agent(
            config=self.agents_config['financial_advisor'],
            verbose=True,
        )

    @agent
    def tax_advisor(self) -> Agent:
        """Tax planning specialist agent."""
        return Agent(
            config=self.agents_config['tax_advisor'],
            verbose=True
        )

    @agent
    def retirement_advisor(self) -> Agent:
        """Retirement planning specialist agent."""
        return Agent(
            config=self.agents_config['retirement_advisor'],
            verbose=True
        )

    @agent
    def strategy_aggregator(self) -> Agent:
        """Strategy integration and aggregation agent."""
        return Agent(
            config=self.agents_config['strategy_aggregator'],
            verbose=True
        )

    # Task Definitions
    # ================

    @task
    def financial_analysis_task(self) -> Task:
        """Core financial analysis task with customer data access."""
        return Task(
            config=self.tasks_config['financial_analysis_task'],
            tools=[self.customer_tool],
            callback=create_task_callback("Financial Analysis Task")
        )

    @task
    def investment_planning_task(self) -> Task:
        """Investment planning task with market research capabilities."""
        return Task(
            config=self.tasks_config['investment_planning_task'],
            tools=[self.search_tool],
            context=[self.financial_analysis_task()],
            callback=create_task_callback("Investment Planning Task")
        )

    @task
    def tax_planning_task(self) -> Task:
        """Tax optimization task with asynchronous execution."""
        return Task(
            config=self.tasks_config['tax_planning_task'],
            tools=[self.search_tool],
            context=[self.financial_analysis_task(), self.investment_planning_task()],
            async_execution=True,  # 🚀 Asynchronous execution
            callback=create_task_callback("Tax Planning Task")
        )

    @task
    def retirement_planning_task(self) -> Task:
        """Retirement planning task with asynchronous execution."""
        return Task(
            config=self.tasks_config['retirement_planning_task'],
            tools=[self.search_tool],
            context=[self.financial_analysis_task(), self.investment_planning_task()],
            async_execution=True,  # 🚀 Asynchronous execution
            callback=create_task_callback("Retirement Planning Task")
        )

    @task
    def strategy_aggregation_task(self) -> Task:
        """Final strategy aggregation task."""
        return Task(
            config=self.tasks_config['strategy_aggregation_task'],
            context=[
                self.financial_analysis_task(), 
                self.investment_planning_task(),
                self.tax_planning_task(), 
                self.retirement_planning_task()
            ],
            callback=create_task_callback("Strategy Aggregation Task")
        )

    # Crew Assembly
    # =============

    @crew
    def crew(self) -> Crew:
        """Assemble and configure the complete crew."""
        return Crew(
            agents=[
                self.financial_advisor(),
                self.tax_advisor(),
                self.retirement_advisor(),
                self.strategy_aggregator()
            ],
            tasks=[
                self.financial_analysis_task(),
                self.investment_planning_task(),
                self.tax_planning_task(),
                self.retirement_planning_task(),
                self.strategy_aggregation_task()
            ],
            process=Process.sequential,  # Sequential execution with async tasks                 # Enable crew memory
            verbose=True                 # Detailed output
        )