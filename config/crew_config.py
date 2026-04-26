from crewai import LLM

llm = LLM(
    model="ollama/gemma:2b",
    base_url="http://localhost:11434",
    temperature=0.5
)