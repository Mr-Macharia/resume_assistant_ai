from agno.workflow.step import Step
from agents.job_requirements import job_requirements_agent

job_step = Step(
    name="Job Requirements Extraction Step",
    description="A step to extract job requirements from a job description.",
    agent = job_requirements_agent
)