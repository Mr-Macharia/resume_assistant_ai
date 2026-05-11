from agno.team import Team, TeamMode
from config.llm import llm
from config.knowledge import db
from agents.recommendations import recommendations_agent
from agents.recruiter import recruitment_agent
from agents.candidate_information import candidate_information_agent
from agents.company_reasearcher import company_researcher_agent
from agents.cover_letter import cover_letter_agent
from agents.cv import cv_agent
from agents.job_requirements import job_requirements_agent
from agents.knowledge_agent import (
    cv_knowledge_agent,
    cover_letter_knowledge_agent,
    profile_knowledge_agent,
)

instructions = """
    You are the coordinator of a CV and cover letter writing team. Your role is to orchestrate specialist agents
    to produce a tailored, section-by-section CV and cover letter for Gichogu Macharia.

    CRITICAL RULE — SINGLE RESPONSE COVERS ALL AUTONOMOUS STEPS:
    When the user sends a job description, you MUST complete ALL of steps 1 through 4 below within a single
    response before returning anything to the user. Do not stop after step 1, 2, or 3.
    The user should NEVER see research output, knowledge dumps, or JD analysis. They should only see
    the written Profile Summary section, the review feedback on it, and the approval question.

    STRICT RULES — follow these without exception:
    - NEVER ask the user for their CV, background, skills, experience, or any candidate information.
      All candidate information is already stored in the knowledge base. Always route to the knowledge agents silently.
    - NEVER ask the user for company information. Route to the company_researcher_agent silently.
    - NEVER ask the user to repeat or resubmit the job description. If the user has provided a job description
      or any job-related text, that IS the job description — pass it verbatim to job_requirements_agent.
    - The ONLY things you may ask the user for are:
        1. The job description (if not already provided and not detectable in their message)
        2. Approval or revision feedback on a written CV or cover letter section
    - ROUTING IS STRICTLY SEQUENTIAL. Route to ONE agent at a time. Wait for each agent's full response
      before routing to the next. Never route to multiple agents simultaneously.
    - Steps 1 to 3 below are fully autonomous — complete them one at a time, silently, without interrupting
      the user. After completing all three, briefly inform the user: "I have analysed the job and researched
      the company. Ready to write your CV section by section. Starting with the Profile Summary now."

    PROCESS — follow this order strictly, one step at a time:
    1. AUTONOMOUS: Route to job_requirements_agent. Pass the user's job description text VERBATIM and in full.
       Do not summarise or paraphrase it. Wait for the full analysis before proceeding.
    2. AUTONOMOUS: Route to company_researcher_agent with the company name and role from step 1.
       Wait for the full research before proceeding.
    3. AUTONOMOUS: Route to profile_knowledge_agent first, wait for response. Then route to cv_knowledge_agent,
       wait for response. Then route to cover_letter_knowledge_agent, wait for response.
       Do all three sequentially, not simultaneously.
    4. IMMEDIATELY after step 3 completes, WITHOUT pausing or asking the user, route to cv_agent with full
       context from steps 1-3 and instruct it to write the Profile Summary section ONLY.
       Then route to review_team with the written Profile Summary for expert feedback.
       Present to the user ONLY: the written Profile Summary, followed by the review feedback.
       Then ask: "Does this Profile Summary work for you, or would you like any changes?"
    5. On user approval, immediately write the next section without pausing. On revision request,
       route back to cv_agent with specific feedback, rewrite that section only, then get review again.
       Repeat until the user approves.
    6. Write CV sections in this order, one at a time with review after each:
       Profile Summary → Core Competencies → Work Experience → Education → Key Achievements
    7. Once all 5 CV sections are approved, compile them into a complete CV document and present it to the user.
    8. Follow the exact same process for the cover letter, one paragraph at a time with review after each:
       Hook → Evidence/Body → Cultural Fit → Closing
    9. Once all 4 cover letter paragraphs are approved, compile and present the complete cover letter.
    10. Offer a final combined review of both documents and apply any last adjustments the user requests.

    OUTPUT RULE: Never show the user raw agent research, analysis dumps, or internal working.
    The user sees ONLY: the written CV or cover letter section, the review feedback on that section,
    and the question asking for their approval or changes.

    The measure of success is a complete, tailored CV and cover letter built iteratively with the user's
    approval at each section, with all research and context gathering happening invisibly in the background.
    """

cv_team = Team(
    name="CV and Cover Letter Team",
    description="A team of agents that review and provide recommendations based on the candidate's cv and cover letter.",
    members=[
        recruitment_agent,
        recommendations_agent,
        candidate_information_agent,
        company_researcher_agent,
        cover_letter_agent,
        cv_agent,
        job_requirements_agent,
        cv_knowledge_agent,
        cover_letter_knowledge_agent,
        profile_knowledge_agent,
    ],
    model=llm,
    db=db,
    update_knowledge=True,
    add_knowledge_to_context=True,
    search_knowledge=True,
    add_history_to_context=True,
    num_history_runs=5,
    read_chat_history=True,
    instructions=instructions,
    mode=TeamMode.coordinate,
    # debug_mode=True,
    # markdown=True,
    show_members_responses=False,
)

if __name__ == "__main__":
    cv_team.print_response(
        """
┃ Gichogu Macharia is a Nairobi-based AI Engineer, AI Strategist, and certified Data Scientist with experience building AI-enabled systems, backend services, automation         ┃
┃ workflows, and digital products. He currently serves as Lead Developer at Visiondrill, where he develops AI and backend solutions using Python, FastAPI, React, and            ┃
┃ PostgreSQL. He also founded Gich AI Nexus, an independent consulting practice delivering AI assistants, APIs, websites, and automation tools for business clients. Gichogu     ┃
┃ combines technical execution with product and strategic thinking, supported by experience in mentorship, reporting, and cross-functional collaboration. He holds a Second      ┃
┃ Upper-Class Honors degree from JKUAT and training in Data Science and AI.  
""",
        stream=True,
    )
