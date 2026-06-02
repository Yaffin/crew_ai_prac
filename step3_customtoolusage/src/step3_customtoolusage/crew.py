from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from step3_customtoolusage.tools.custom_tool import CustomerInfoTool
from crewai_tools import SerperDevTool

@CrewBase
class FinancialAdvisorCrew:
    """Financial Advisor crew for analyzing customer data and providing recommendations"""
    
    @agent
    def financial_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_advisor'], 
            verbose=True
        )

    @task
    def analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['analysis_task'], 
            tools=[CustomerInfoTool()]  # Database tool only for analysis
        )

    @task
    def investment_task(self) -> Task:
        return Task(
            config=self.tasks_config['investment_task'], 
            context=[self.analysis_task()],  # Uses output from analysis task
            tools=[SerperDevTool()]  # Web search tool only for investment research
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[self.financial_advisor()],
            tasks=[self.analysis_task(), self.investment_task()],
            process=Process.sequential,
            verbose=True
        )