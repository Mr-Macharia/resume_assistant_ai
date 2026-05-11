from agno.workflow.step import Step
from agents.cv import cv_agent

cv_step = Step(
    name="Cv Writing Step",
    description="A step to write a CV for the candidate.",
    agent = cv_agent
)