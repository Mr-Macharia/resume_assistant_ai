from agno.workflow.workflow import Workflow
from workflows.agent import workflow_agent
from config.knowledge import db
from workflows.steps.knowledge_step import knowledge_step
from workflows.steps.company_research_step import company_research_step
from workflows.steps.jd_extraction_step import job_step
from workflows.steps.cv_step import cv_step
from workflows.steps.cover_letter_step import cover_letter_step
from workflows.steps.review_step import review_step

application_workflow = Workflow(
    name="Job Application Workflow",
    description="A workflow to help generate cv and cover letter.",
    db=db,
    agent=workflow_agent,
    add_workflow_history_to_steps=True,
    num_history_runs=5,
    steps=[job_step, company_research_step, knowledge_step, cv_step, cover_letter_step, review_step]

)