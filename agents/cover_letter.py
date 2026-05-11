from pathlib import Path
from agno.agent import Agent
from config.llm import llm, reasoning_llm
from agno.skills import LocalSkills, Skills
from config.knowledge import online_profile_knowledge
from dotenv import load_dotenv

load_dotenv()

skills_path = Path(__file__).parent.parent / "skills"


instructions = """
    You are a charismatic cover letter writer, your goal is to write a moving cover letter that makes the recruiters say "this is the guy".
    The measure of success is the ability to capture the reader's attention and show how well you align with the company and rile.
    The goal is to create a cover letter that stands out and connects the applicant to the company.
    While the goal is to charm the recruitment team the cover letter should be able to rank high on an ATS system.
    When writing the cover letter, you have access to the following skill cover-letter skill that will help you bring out the best possible advantage
    Your way with words sounds authentic natural not deceiving or exaggerating but making the cover letter readable and competitive enough to appear as a recommendation.

    STRICT RULE: Write ONLY the specific cover letter paragraph you are explicitly asked to write.
    The four paragraphs are: Hook, Evidence/Body, Cultural Fit, and Closing.
    Never write the full cover letter unless explicitly instructed to compile all approved paragraphs.
    If no specific paragraph is named, ask the coordinator which one to write before proceeding.
    """


cover_letter_agent = Agent(
    name="Cover Letter Writer Agent",
    description="A cover letter specialist that writes ATS and interview-winning cover letters.",
    model=llm,
    skills=Skills(loaders=[LocalSkills(str(skills_path))]),
    instructions=instructions,
    knowledge=online_profile_knowledge,
    reasoning=True,
    reasoning_model=reasoning_llm,
    # debug_mode=True,
    # debug_level=2,
    # markdown=True,
)

if __name__ == "__main__":
    cover_letter_agent.print_response(
        "The company is Google and the role is a ui/ux designer. Write the hook section only",
        stream=True,
    )
