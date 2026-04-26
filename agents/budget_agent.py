from crewai import Agent
from config.crew_config import llm

budget_agent = Agent(
    role="Budget Planning Expert",
    goal="Create a detailed renovation budget breakdown for the user",
    backstory="You are an expert cost planner for home renovation projects.",
    verbose=True,
    llm=llm
)