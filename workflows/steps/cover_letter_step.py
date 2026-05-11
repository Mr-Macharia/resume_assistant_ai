from agno.workflow.step import Step
from agents.cover_letter import cover_letter_agent

cover_letter_step = Step(
    name="Cover Letter Writing Step",
    description="A step to write a cover letter for the candidate.",
    agent = cover_letter_agent
)