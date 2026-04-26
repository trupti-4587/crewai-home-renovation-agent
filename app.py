import streamlit as st
from crewai import Crew

from tasks.renovation_tasks import (
    requirement_task,
    budget_task,
    design_task,
    rendering_task,
    contractor_task,
    final_report_task
)

from agents.requirement_agent import requirement_agent
from agents.budget_agent import budget_agent
from agents.design_agent import design_agent
from agents.rendering_agent import rendering_agent
from agents.contractor_agent import contractor_agent
from agents.final_report_agent import final_report_agent


st.set_page_config(
    page_title="Home Renovation Planner Agent",
    page_icon="🏠",
    layout="wide"
)


st.markdown("""
<style>
.main {
    background: linear-gradient(to right, #f8fbff, #eef6ff);
}

h1 {
    color: #1f3c88;
}

[data-testid="stSidebar"] {
    background: #f4f8ff;
}

.stButton > button {
    width: 100%;
    border-radius: 12px;
    height: 3em;
    font-size: 16px;
    font-weight: 600;
    background-color: #1f3c88;
    color: white;
    border: none;
}

.stButton > button:hover {
    background-color: #16306b;
}

.block-container {
    padding-top: 2rem;
}

.custom-card {
    background: white;
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)


def run_home_renovation_planner():
    crew = Crew(
        agents=[
            requirement_agent,
            budget_agent,
            design_agent,
            rendering_agent,
            contractor_agent,
            final_report_agent
        ],
        tasks=[
            requirement_task,
            budget_task,
            design_task,
            rendering_task,
            contractor_task,
            final_report_task
        ],
        verbose=True
    )

    result = crew.kickoff()
    return result


st.markdown("""
# 🏡 Smart Home Renovation Planner



Transform your room into a modern dream space with complete planning, budget analysis, design suggestions, contractor workflow, and final renovation roadmap.
""")


with st.sidebar:
    st.header("Project Inputs")

    room_type = st.selectbox(
        "Select Room Type",
        [
            "Living Room",
            "Kitchen",
            "Bedroom",
            "Bathroom",
            "Office Room",
            "Dining Room"
        ]
    )

    budget = st.number_input(
        "Enter Budget",
        min_value=10000,
        max_value=1000000,
        value=50000,
        step=5000
    )

    design_style = st.selectbox(
        "Preferred Style",
        [
            "Modern",
            "Minimalist",
            "Luxury",
            "Traditional",
            "Contemporary",
            "Scandinavian",
            "Industrial"
        ]
    )

    room_image = st.file_uploader(
        "Upload Room Image",
        type=["jpg", "jpeg", "png"]
    )

    inspiration_image = st.file_uploader(
        "Upload Inspiration Image",
        type=["jpg", "jpeg", "png"]
    )

    generate_button = st.button("Generate Renovation Plan")


col1, col2 = st.columns([2, 1])

with col1:
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("Final Renovation Report")

    if generate_button:
        with st.spinner("Generating your smart renovation roadmap..."):
            result = run_home_renovation_planner()

            st.success("Renovation plan generated successfully")
            st.markdown("## Complete Renovation Roadmap")

            if hasattr(result, "raw"):
                st.markdown(result.raw)
            else:
                st.write(result)
    else:
        st.info("Fill all project inputs and click Generate Renovation Plan")

    st.markdown('</div>', unsafe_allow_html=True)


with col2:
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("Project Summary")

    st.metric("Room Type", room_type)
    st.metric("Budget", f"${budget}")
    st.metric("Design Style", design_style)

    st.markdown("### Included Features")
    st.write("✔ Requirement Analysis")
    st.write("✔ Budget Planning")
    st.write("✔ Interior Design Suggestions")
    st.write("✔ Rendering Prompt Generation")
    st.write("✔ Contractor Planning")
    st.write("✔ Final Renovation Report")

    st.markdown('</div>', unsafe_allow_html=True)