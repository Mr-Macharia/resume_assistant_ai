from agno.workflow.step import Step
from agents.company_reasearcher import company_researcher_agent

company_research_step = Step(
    name="Company Research Step",
    description="A step to gather comprehensive information about a company.",
    agent = company_researcher_agent
)