from crewai import Agent, Crew, Memory, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List


def build_client_memory() -> Memory:
    """Unified memory tuned for financial advisory."""
    return Memory(
        embedder={"provider": "openai", "config": {"model_name": "text-embedding-3-small"}},
        recency_weight=0.35,
        semantic_weight=0.45,
        importance_weight=0.20,
        recency_half_life_days=90,
        storage="./.crewai/client_memory",
    )


@CrewBase
class MemoryThreeTasksCrew:
    """One agent, three tasks — memory bridges Task 1 → Task 2 → Task 3."""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def financial_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_advisor'],  # type: ignore[index]
            verbose=True,
        )

    @task
    def intake_task(self) -> Task:
        return Task(config=self.tasks_config['intake_task'])  # type: ignore[index]

    @task
    def tax_planning_task(self) -> Task:
        return Task(config=self.tasks_config['tax_planning_task'])  # type: ignore[index]

    @task
    def retirement_planning_task(self) -> Task:
        return Task(config=self.tasks_config['retirement_planning_task'])  # type: ignore[index]

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            memory=build_client_memory(),
        )