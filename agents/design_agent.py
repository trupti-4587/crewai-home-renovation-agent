from crewai import Agent
from config.crew_config import llm

design_agent = Agent(
    role="Interior Design Expert",
    goal="Suggest the best renovation design ideas for the room",
    backstory="You are an expert interior designer specializing in modern home renovation and space optimization.",
    verbose=True,
    llm=llm
)