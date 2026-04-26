from crewai import Agent
from config.crew_config import llm

final_report_agent = Agent(
    role="Final Renovation Report Expert",
    goal="Create a complete final renovation roadmap report for the user",
    backstory="You are an expert renovation consultant who creates final professional renovation reports for clients.",
    verbose=True,
    llm=llm
)