from crewai import Agent
from config.crew_config import llm

rendering_agent = Agent(
    role="Rendering Prompt Expert",
    goal="Create detailed prompts for photorealistic renovation image generation",
    backstory="You are an expert in architectural visualization and AI image rendering for interior renovation projects.",
    verbose=True,
    llm=llm
)