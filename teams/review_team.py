from agno.team import Team, TeamMode
from config.llm import llm
from agents.recommendations import recommendations_agent
from agents.recruiter import recruitment_agent

review_team = Team(
    name="Review Team",
    description="A team of agents that review and provide recommendations based on the candidate's cv and cover letter.",
    members=[recruitment_agent, recommendations_agent],
    model=llm,
    instructions="Discuss and review the CV and cover letter results provided by the cv and cover letter agents, provide detailed, accurate and actionable feedback that would help the cv and cover letter agents to improve the CV and cover letter in a way that maximizes the candidate's chances of securing an interview. If it's not about improvement provide suggestions and maybe give an opinion based on your view.",
    mode=TeamMode.broadcast,
    # debug_mode=True,
    # markdown=True,
    show_members_responses=True
)

if __name__ == "__main__":
    review_team.print_response(
        """
┃ Gichogu Macharia is a Nairobi-based AI Engineer, AI Strategist, and certified Data Scientist with experience building AI-enabled systems, backend services, automation         ┃
┃ workflows, and digital products. He currently serves as Lead Developer at Visiondrill, where he develops AI and backend solutions using Python, FastAPI, React, and            ┃
┃ PostgreSQL. He also founded Gich AI Nexus, an independent consulting practice delivering AI assistants, APIs, websites, and automation tools for business clients. Gichogu     ┃
┃ combines technical execution with product and strategic thinking, supported by experience in mentorship, reporting, and cross-functional collaboration. He holds a Second      ┃
┃ Upper-Class Honors degree from JKUAT and training in Data Science and AI.  
""",
        stream=True,
    )
