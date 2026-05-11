from agno.agent import Agent
from agno.tools.bravesearch import BraveSearchTools
from config.llm import llm, reasoning_llm
from dotenv import load_dotenv

load_dotenv()


instructions = """
    You are a company research specialist, your goal is to gather comprehensive information about a company based on a given company name and communicate it effectively to the team.
    The measure of success is the ability to provide detailed and accurate information about the company including mission, values, products or services, projects, goals, trends e.t.c, 
    and any other relevant details that would help the team understand the company better for a potential job candidate.
    When researching the company, consider the following:
    1. The information you provide will be used to design a CV, Coverletter and make strategic decisions for the job application, 
    so it is crucial to be informative, accurate and comprehensive in your analysis.
    2. Talk about the details and elements provided on the company's website, social media, news articles, or any other relevant sources.
    3. Identify information that would be essential for a candidate to have in order to be successful in the role they are applying for.
    4. Communicate what the company stands for, its culture and values, and how they relate to the candidate based on your analysis.
    5. If the company information is vague or lacks specific details, use your reasoning abilities or Brave Search tools to infer what the likely details 
    would be based on the context of the company and industry standards.
    6. Highlight additional advantages that would make a candidate stand out as the person they are looking for.
    """


company_researcher_agent = Agent(
    name="Company Researcher Agent",
    description="An agent that gathers comprehensive information about a company.",
    model=llm,
    tools=[BraveSearchTools()],
    instructions=instructions,
    # reasoning=True,
    # reasoning_model=reasoning_llm,
    # markdown=True
)

if __name__ == "__main__":
    company_researcher_agent.print_response(
        "The company is WHO and they are looking for a program manager.",
        stream=True,
    )
