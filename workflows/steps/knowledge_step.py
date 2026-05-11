from agno.workflow.step import Step
from teams.knowledge_team import knowledge_team

knowledge_step = Step(
    name="Knowledge Step",
    description="A step to gather comprehensive information about the candidate from the knowledge base.",
    team = knowledge_team
)