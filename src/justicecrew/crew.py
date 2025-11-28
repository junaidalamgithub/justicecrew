from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class Justicecrew():
    """Justicecrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def prosecutor(self) -> Agent:
        return Agent(
            config=self.agents_config['prosecutor'], # type: ignore[index]
            verbose=True,
            allow_delegation=False
        )

    @agent
    def defense_lawyer(self) -> Agent:
        return Agent(
            config=self.agents_config['defense_lawyer'], # type: ignore[index]
            verbose=True,
            allow_delegation=False
        )
    
    @agent
    def judge(self) -> Agent:
        return Agent(
            config=self.agents_config['judge'], # type: ignore[index]
            verbose=True,
            allow_delegation=False
        )

### The tasks for the crew ###
    @task
    def opening_permission(self) -> Task:
        return Task(
            config=self.tasks_config['opening_permission'], # type: ignore[index]
        )
    
    @task
    def opening_prosecution(self) -> Task:
        return Task(
            config=self.tasks_config['opening_prosecution'], # type: ignore[index]
        )

    @task
    def opening_defense(self) -> Task:
        return Task(
            config=self.tasks_config['opening_defense'], # type: ignore[index]
        )

    @task
    def prosecution_case_in_chief(self) -> Task:
        return Task(
            config=self.tasks_config['prosecution_case_in_chief'], # type: ignore[index]
        )
    
    @task
    def defense_cross_examination(self) -> Task:
        return Task(
            config=self.tasks_config['defense_cross_examination'], # type: ignore[index]
        )
    @task
    def defense_case(self) -> Task:
        return Task(
            config=self.tasks_config['defense_case'], # type: ignore[index]
        )
    
    @task
    def prosecution_rebuttal(self) -> Task:
        return Task(
            config=self.tasks_config['prosecution_rebuttal'], # type: ignore[index]
        )
    @task
    def judge_final_verdict(self) -> Task:
        return Task(
            config=self.tasks_config['judge_final_verdict'], # type: ignore[index]
        )
    
##### The crew definition #####
    @crew
    def crew(self) -> Crew:
        """Creates the Justicecrew crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
