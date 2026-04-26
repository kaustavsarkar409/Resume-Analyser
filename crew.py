from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class MyNewProject():
    """MyNewProject crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def resume_analyzer(self) -> Agent:
        return Agent(
            config=self.agents_config['resume_analyzer'],
            llm="openrouter/openai/gpt-4o-mini",
            verbose=True
        )

    @agent
    def job_analyzer(self) -> Agent:
        return Agent(
            config=self.agents_config['job_analyzer'],
            llm="openrouter/openai/gpt-4o-mini",
            verbose=True
        )

    @agent
    def application_strategist(self) -> Agent:
        return Agent(
            config=self.agents_config['application_strategist'],
            llm="openrouter/openai/gpt-4o-mini",
            verbose=True
        )

    @task
    def analyze_resume(self) -> Task:
        return Task(
        config=self.tasks_config['analyze_resume'],
    )

    @task
    def analyze_job(self) -> Task:
        return Task(
        config=self.tasks_config['analyze_job'],
    )

    @task
    def create_application(self) -> Task:
        return Task(
        description="""
        Using the resume and job analysis, generate:
        - Professional Summary
        - Resume Highlights
        - Cover Letter
        """,
        expected_output="""
        Output must include:
        - Professional Summary
        - Resume Highlights
        - Cover Letter
        """,
        agent=self.application_strategist(),
        output_file='output.md'
    )

    @crew
    def crew(self) -> Crew:
        return Crew(
    agents=self.agents,
    tasks=[
        self.analyze_resume(),
        self.analyze_job(),
        self.create_application()
    ],
    process=Process.sequential,
    verbose=True,
)
   