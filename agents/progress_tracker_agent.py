from crewai import Agent
from config.crew_config import llm

progress_tracker_agent = Agent(
    role="Renovation Progress Tracking Expert",
    goal="Automatically track renovation progress and execution status",
    backstory="""
    You are an expert renovation project manager.
    You monitor completed work, pending tasks,
    contractor workflow, next execution phase,
    and estimated completion timelines.
    """,
    verbose=True,
    llm=llm
)