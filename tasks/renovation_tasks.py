from crewai import Task

from agents.image_analysis_agent import image_analysis_agent
from agents.requirement_agent import requirement_agent
from agents.auto_budget_agent import auto_budget_agent
from agents.budget_agent import budget_agent
from agents.design_agent import design_agent
from agents.rendering_agent import rendering_agent
from agents.contractor_agent import contractor_agent
from agents.progress_tracker_agent import progress_tracker_agent
from agents.final_report_agent import final_report_agent


image_analysis_task = Task(
    description="""
    Automatically analyze the uploaded room image.

    Detect:

    room type,
    wall condition,
    flooring condition,
    lighting quality,
    furniture arrangement,
    and renovation problems.

    Generate a detailed room inspection report
    without manual user input.
    """,
    expected_output="Detailed automatic room image analysis report",
    agent=image_analysis_agent
)


requirement_task = Task(
    description="""
    Analyze the room renovation request.
    Understand room type, budget, preferred style,
    and suggest renovation direction.
    """,
    expected_output="Detailed renovation requirement analysis report",
    agent=requirement_agent
)


auto_budget_task = Task(
    description="""
    Automatically estimate the renovation budget
    based on room image analysis and renovation scope.

    Generate:

    basic plan,
    standard plan,
    premium plan,

    and suggest the best optimized budget plan.
    """,
    expected_output="Automatic smart renovation budget recommendation report",
    agent=auto_budget_agent
)


budget_task = Task(
    description="""
    Based on renovation requirements,
    create a budget breakdown including
    painting, flooring, furniture,
    lighting, labor cost, and contingency cost.
    """,
    expected_output="Detailed renovation budget plan",
    agent=budget_agent
)


design_task = Task(
    description="""
    Based on the renovation requirements and budget,
    suggest the best design improvements including
    wall colors, false ceiling, lighting,
    furniture placement, flooring style,
    storage optimization, and decorative elements.
    """,
    expected_output="Detailed interior design improvement plan",
    agent=design_agent
)


rendering_task = Task(
    description="""
    Based on renovation requirements, budget, and design plan,
    create a highly detailed photorealistic image generation prompt
    for the renovated room.

    Include:

    wall colors,
    flooring,
    lighting,
    furniture arrangement,
    luxury finishes,
    decorative elements,
    realistic architecture details.
    """,
    expected_output="Detailed AI image generation prompt for room rendering",
    agent=rendering_agent
)


contractor_task = Task(
    description="""
    Based on renovation requirements, design plan,
    and budget planning, create a contractor workflow
    and execution timeline.

    Include:

    work phases,
    estimated completion time,
    labor scheduling,
    contractor coordination,
    and execution roadmap.
    """,
    expected_output="Detailed renovation execution timeline and contractor planning report",
    agent=contractor_agent
)


progress_tracking_task = Task(
    description="""
    Automatically track renovation progress.

    Monitor:

    completed work,
    pending work,
    next execution phase,
    contractor status,
    and estimated project completion.

    Generate a professional progress tracking report.
    """,
    expected_output="Detailed renovation progress tracking report",
    agent=progress_tracker_agent
)


final_report_task = Task(
    description="""
    Based on all previous outputs,
    create a complete professional final renovation roadmap.

    Include:

    renovation summary,
    final budget overview,
    design improvement summary,
    rendering plan summary,
    contractor execution timeline,
    and final action checklist.
    """,
    expected_output="Complete final renovation roadmap report",
    agent=final_report_agent
)