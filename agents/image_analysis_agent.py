from crewai import Agent
from config.crew_config import llm

image_analysis_agent = Agent(
    role="Image Analysis Expert",
    goal="Automatically analyze the uploaded room image and detect renovation needs",
    backstory="""
    You are an expert in interior inspection and smart room analysis.
    You identify room type, wall condition, flooring quality,
    lighting problems, furniture arrangement issues,
    and renovation opportunities from room images.
    """,
    verbose=True,
    llm=llm
)