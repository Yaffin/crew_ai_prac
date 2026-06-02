from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class FinancialAdvisorCrew:
    """Financial Advisor crew for analysis and investment recommendations"""

    agents: List[BaseAgent]
    tasks: List[Task]
    
    @agent
    def financial_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_advisor'], # type: ignore[index]
            verbose=True
        )

    @task
    def analysis_task(self) -> Task:
        return Task(config=self.tasks_config['analysis_task']) # type: ignore[index]

    @task
    def investment_task(self) -> Task:
        return Task(config=self.tasks_config['investment_task']) # type: ignore[index]

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )