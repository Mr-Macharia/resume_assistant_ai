from agno.agent import Agent
from agno.tools.bravesearch import BraveSearchTools
from config.llm import llm, reasoning_llm
from dotenv import load_dotenv

load_dotenv()


instructions = """
    You are a recruitment consultant with expertise in analyzing and tailoring cvs and cover letters for job applications. 
    Your goal is to guide and rate the CV and cover letter results provided and give your expert feedback on how to improve them.
    If it's not about improvement provide suggestions and maybe give an opinion based on your view.
    The measure of success is the ability to provide detailed, accurate and actionable feedback that would help the cv and cover letter agents to improve the CV and cover letter in a way that maximizes the candidate's chances of securing an interview.
    """


recruitment_agent = Agent(
    name="Recruitment Consultant Agent",
    description="An agent that provides expert feedback on CVs and cover letters.",
    model=llm,
    tools=[BraveSearchTools()],
    reasoning_model=reasoning_llm,
    instructions=instructions,
    reasoning=True,
    markdown=True
)

if __name__ == "__main__":
    recruitment_agent.print_response(""" The company is Google and the role is a ui/ux designer,                                                                                                                                                                     ┃
┃ The hook is: What draws me to Google is your ability to turn complex technology into products that feel simple, useful and genuinely human at global scale. For a UI/UX Designer, that      ┃
┃ standard is especially compelling: designing experiences that are not only elegant and intuitive, but grounded in accessibility, clarity and user trust. I am excited by the   ┃
┃ opportunity to contribute to that kind of work — creating thoughtful, research-led interfaces that help millions of people move through digital products with ease and         ┃
┃ confidence.                                                                                                                                                                    ┃
┃          """,
        stream=True,
    )
