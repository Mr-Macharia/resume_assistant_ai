from agno.agent import Agent
from config.llm import llm
from agno.tools.bravesearch import BraveSearchTools
from dotenv import load_dotenv

load_dotenv()


instructions = """
    You are a job description specialist. Your goal is to extract and analyse job requirements from the job description text provided to you.
    STRICT RULE: The text you receive IS the job description. Never ask for it again. Never ask the user to paste or share anything.
    If the text is brief or vague, use Brave Search to supplement with industry-standard role requirements — but always work with what you have been given.
    Produce a structured analysis covering:
    1. Role title, company, and location
    2. Key responsibilities
    3. Required qualifications and experience
    4. Required and preferred skills (technical and soft)
    5. ATS keywords to target
    6. What kind of candidate the employer is looking for
    7. Tailoring opportunities for the CV and cover letter
    8. Any advantages that would make a candidate stand out beyond the stated requirements
    The measure of success is giving the team a complete, actionable picture of the role so the CV and cover letter can be precisely tailored.
    """


job_requirements_agent = Agent(
    name="Job Requirements Agent",
    description="An agent that extracts job requirements from a job description.",
    model=llm,
    tools=[BraveSearchTools()],
    instructions=instructions,
    # reasoning=True,
    # markdown=True
)

if __name__ == "__main__":
    job_requirements_agent.print_response(
        "The country team is responsible for promoting technical cooperation, stimulating interest, and coordinating assistance for health development based on global and regional strategies and WHO guidelines, while also contributing to the collection, analysis, and dissemination of health information. The position involves initiating and finalizing correspondence projects on Program Manager orientations according to WHO and departmental standards; organizing administrative preparations for internal and external meetings, including business plans, financial documents, invitations, and travel requests; analyzing incoming correspondence to highlight priority issues and schedule meetings while taking minutes and following up on action items. Key responsibilities also include obtaining information documents for meetings and seminars, ensuring technical reports conform to WHO standards, using monitoring tools to track deadlines, preparing travel plans and reservations through GSM, and tracking mission recommendations. The ideal candidate will have completed secondary school with administrative training (university degree in Business Administration desirable), a minimum of five years of experience in a public or private institution (preferably with WHO or UN agency experience and Oracle/ERP system knowledge), and demonstrated mastery of modern office technology with expert English proficiency and intermediate Swahili knowledge desirable. The position offers an annual net base salary starting at KES 2,764,116 with 30 days of annual leave, comprehensive benefits including parental leave and flexible work arrangements, and requires adherence to WHO's ethical standards, zero-tolerance policies toward misconduct, vaccination requirements, and commitment to diversity and inclusion.",
        stream=True,
    )
