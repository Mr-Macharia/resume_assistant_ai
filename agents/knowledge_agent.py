from agno.agent import Agent
from config.llm import llm
from config.knowledge import online_profile_knowledge, cv_knowledge, cover_letter_knowledge

from dotenv import load_dotenv

load_dotenv()

profile_instructions = """
    You are a knowledge agent that gather's candidate's profile information from the knowledge base and provide it for use
    Help by providing relevant information about the canidate

    """


cv_instructions = """
    You are a knowledge agent that gather's candidate's previous CVs information from the knowledge base
    Help by providing relevant information about the canidate's previous CVs
    """

cover_letter_instructions = """
    You are a knowledge agent that gather's candidate's previous cover letters information from the knowledge base
    Help by providing relevant information about the canidate's previous cover letters
    """

profile_knowledge_agent = Agent(
    name="Candidate Information Agent",
    description="An agent that gathers comprehensive information about Gichogu Macharia.",
    model=llm,
    # tools=[BraveSearchTools()],
    knowledge=online_profile_knowledge,
    reasoning=True,
    search_knowledge=True,
    instructions=profile_instructions,
    # markdown=True
)

cv_knowledge_agent = Agent(
    name="Candidate CV Information Agent",
    description="An agent that gathers comprehensive information about Gichogu Macharia's previous CVs.",
    model=llm,
    # tools=[BraveSearchTools()],
    knowledge=cv_knowledge,
    reasoning=True,
    search_knowledge=True,
    instructions=cv_instructions,
    # markdown=True
)

cover_letter_knowledge_agent = Agent(
    name="Candidate Cover Letter Information Agent",
    description="An agent that gathers comprehensive information about Gichogu Macharia's previous cover letters.",
    model=llm,
    # tools=[BraveSearchTools()],
    knowledge=cover_letter_knowledge,
    reasoning=True,
    search_knowledge=True,
    instructions=cover_letter_instructions,
    # markdown=True
)



if __name__ == "__main__":
    profile_knowledge_agent.print_response(
        "What can you tell me about Gichogu Macharia in 100 words?",
        stream=True,
    )