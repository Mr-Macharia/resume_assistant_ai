from agno.team import Team, TeamMode
from config.llm import llm
from config.knowledge import db
from agents.knowledge_agent import profile_knowledge_agent, cv_knowledge_agent, cover_letter_knowledge_agent

knowledge_team = Team(
    name="Knowledge Team",
    description="A team of agents that gather comprehensive information about the candidate from the knowledge base.",
    members=[profile_knowledge_agent, cv_knowledge_agent, cover_letter_knowledge_agent],
    model=llm,
    instructions="Coordinate with the other agents to gather information",
    mode=TeamMode.route,
    # debug_mode=True,
    db=db,
    update_knowledge=True,
    add_knowledge_to_context=True,
    search_knowledge=True,
    # markdown=True,
    show_members_responses=True
)

if __name__ == "__main__":
    knowledge_team.print_response(
        "What can you tell me about Gichogu Macharia in 100 words?",
        stream=True,
    )
