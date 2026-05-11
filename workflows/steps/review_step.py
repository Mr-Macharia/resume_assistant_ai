from agno.workflow.step import Step
from teams.review_team import review_team

review_step = Step(
    name="Cv Writing Step",
    description="A step to write a CV for the candidate.",
    team = review_team
)