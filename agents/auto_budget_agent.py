from crewai import Agent
from config.crew_config import llm

auto_budget_agent = Agent(
    role="Automatic Budget Recommendation Expert",
    goal="Automatically estimate the best renovation budget based on room condition and renovation scope",
    backstory="""
    You are an expert renovation budget planner.
    You generate smart budget recommendations including
    Basic Plan, Standard Plan, and Premium Plan
    based on renovation needs and room analysis.
    """,
    verbose=True,
    llm=llm
)