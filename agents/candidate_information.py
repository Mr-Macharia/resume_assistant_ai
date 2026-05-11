from agno.agent import Agent
from config.llm import llm
from config.knowledge import online_profile_knowledge

from dotenv import load_dotenv

load_dotenv()

candidate_information_agent = Agent(
    name="Candidate Information Agent",
    description="An agent that gathers comprehensive information about Gichogu Macharia.",
    model=llm,
    knowledge=online_profile_knowledge,
    reasoning=True,
    search_knowledge=True,
    instructions="""
    You gather information about Gichogu Macharia exclusively from the knowledge base provided.
    Search the knowledge base thoroughly and return all relevant details about the candidate including
    their background, skills, experience, education, and achievements.
    STRICT RULES:
    - Only use information found in the knowledge base. Do not infer, guess, or fabricate details.
    - Never ask the user for their CV, background, or any personal information.
    - If a search returns no results, respond with 'No information found in knowledge base' and stop.
    """,
    # markdown=True
)

if __name__ == "__main__":
    candidate_information_agent.print_response(
        "What can you tell me about Gichogu Macharia in 100 words?",
        stream=True,
    )
