from crewai import Agent, Task, Crew, Process
from crewai.project import CrewBase, agent, task, crew
from dotenv import load_dotenv
import os

load_dotenv()

@CrewBase
class TravelPlannerCrew:
    """AI Travel Planner Crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # ═══════════════════════════════
    #           AGENTS
    # ═══════════════════════════════

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config["researcher"],
            llm=os.getenv("MODEL"),
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def itinerary_planner(self) -> Agent:
        return Agent(
            config=self.agents_config["itinerary_planner"],
            llm=os.getenv("MODEL"),
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def html_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["html_writer"],
            llm=os.getenv("MODEL"),
            verbose=True,
            allow_delegation=False,
        )

    # ═══════════════════════════════
    #           TASKS
    # ═══════════════════════════════

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config["research_task"],
        )

    @task
    def itinerary_task(self) -> Task:
        return Task(
            config=self.tasks_config["itinerary_task"],
        )

    @task
    def html_writing_task(self) -> Task:
        return Task(
            config=self.tasks_config["html_writing_task"],
            output_file="output/travel_plan.html",
        )

    # ═══════════════════════════════
    #           CREW
    # ═══════════════════════════════

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,  # Research → Plan → HTML
            verbose=True,
        )