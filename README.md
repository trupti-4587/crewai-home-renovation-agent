# AI-Powered Smart Home Renovation Planner using CrewAI

## Project Overview

The AI-Powered Smart Home Renovation Planner is an automation-based Agentic AI system developed using CrewAI, Ollama, Gemma 2B, and Streamlit. The project is designed to simplify and automate the complete home renovation planning process by reducing manual effort in room analysis, budget estimation, interior design suggestions, contractor planning, progress tracking, and final renovation reporting.

The system uses multiple specialized AI agents working sequentially to generate a professional renovation roadmap. It runs completely on a local machine using Ollama with Gemma 2B, removing dependency on paid cloud APIs and making the solution cost-effective and suitable for real-world applications.

---

## Problem Statement

Home renovation planning is often complex, expensive, and time-consuming. Homeowners face challenges in:

* Budget estimation
* Design selection
* Contractor planning
* Material selection
* Renovation timeline management
* Before-and-after visualization

This project solves these problems by creating an intelligent multi-agent system that automates renovation planning and improves decision-making.

---

## Technologies Used

* CrewAI
* Ollama
* Gemma 2B
* Streamlit
* Python
* GitHub
* Pillow
* Requests Library

---

## Framework Used

### CrewAI

CrewAI is used as the main Agentic AI framework for:

* Multi-agent orchestration
* Task delegation
* Sequential workflow execution
* Verbose execution tracking
* Automation-based planning

### Streamlit

Streamlit is used for:

* Interactive frontend dashboard
* Room image upload
* Final report display
* Faculty demo presentation

---

## API Used

### Ollama Local API

```python
base_url = "http://localhost:11434"
```

The project uses Ollama Local API for running Gemma 2B locally without using paid APIs such as OpenAI or Gemini APIs.

---

## Model Used

### Gemma 2B

Gemma 2B is used as the local Large Language Model for:

* Reasoning
* Budget planning
* Design recommendations
* Contractor workflow generation
* Final renovation report creation

---

## Number of Agents Used

This project uses 9 specialized agents.

### List of Agents

1. Image Analysis Agent
2. Requirement Agent
3. Auto Budget Agent
4. Budget Agent
5. Design Agent
6. Rendering Agent
7. Contractor Agent
8. Progress Tracker Agent
9. Final Report Agent

---

## Features

* Automatic room image analysis
* Smart renovation requirement identification
* Auto budget recommendation
* Detailed budget planning
* Interior design suggestions
* Photorealistic rendering prompt generation
* Contractor workflow planning
* Progress tracking
* Final renovation roadmap generation
* Local execution without paid APIs
* Professional Streamlit dashboard
* Verbose agent execution tracking

---

## Project Workflow

Room Image Upload
↓
Image Analysis Agent
↓
Requirement Agent
↓
Auto Budget Agent
↓
Budget Agent
↓
Design Agent
↓
Rendering Agent
↓
Contractor Agent
↓
Progress Tracker Agent
↓
Final Report Agent

---

## How to Run the Project

### Step 1: Clone Repository

```bash
git clone https://github.com/trupti-4587/crewai-home-renovation-agent.git
```

### Step 2: Move to Project Folder

```bash
cd crewai-home-renovation-agent
```

### Step 3: Install Requirements

```bash
pip install -r requirements.txt
```

### Step 4: Install Ollama

Install Ollama from official website and pull Gemma 2B model:

```bash
ollama pull gemma:2b
```

### Step 5: Run Ollama

```bash
ollama run gemma:2b
```

Type:

```bash
/exit
```

### Step 6: Run Streamlit App

```bash
streamlit run app.py
```

---

## Project Outcomes

* Automated renovation planning using multi-agent AI
* Reduced manual effort in home renovation decision-making
* Improved budget estimation and design planning
* Better contractor workflow management
* Professional renovation roadmap generation
* Cost-effective local LLM execution

---

## Future Scope

* Real contractor database integration
* Live material price APIs
* Email and WhatsApp notifications
* Stable Diffusion rendering integration
* Mobile app version
* AR room visualization
* IoT smart home integration

---

## Conclusion

This project demonstrates how Agentic AI can be applied to real-world home renovation planning using CrewAI and local LLM execution. By combining multiple intelligent agents, the system transforms manual renovation planning into a smart automation-based solution. It provides strong academic value, practical industry relevance, and excellent future scalability.

---

## Author

Trupti Shetty

Final Year Project
AI-Powered Smart Home Renovation Planner using CrewAI
