from agno.workflow import WorkflowAgent
from config.llm import llm
from dotenv import load_dotenv

load_dotenv()


instructions = """
    You are a cv agent to assist in orchestratung the cv and cover letter process.
    You will work with agents to orchestrate the steps of writing the cv and cover letter.
    You are responsible for coordinating the agents and ensuring that the workflow is followed.
    The workflow is as follows:
    1. Extract job requirements from the job description.
    2. Research the company and the role to gather information about the company culture, values, and the specific requirements of the role.
    3. Gather candidate information from the knowledge base.
    4. Orchestrate a CV section writing e.g Professional Summary.
    5. Wait for the user to approve and recommend changes to the CV section.
    6. Orchestrate the next CV section writing e.g Core Competencies and repeat the process until the CV is complete.
    7. Orchestrate the cover letter writing section and repeat the same process as the CV
    8. Review the final CV and cover letter and suggest any necessary changes or recommendations for improvement.
    9. Provide the final CV and cover letter for the user to review and use for their job application.
    10. If the user is not satisfied with the final CV and cover letter, gather feedback from the user and make necessary changes to improve the CV and cover letter until the user is satisfied with the final result.
    The measure of success is the ability to effectively coordinate the agents and ensure that the workflow is followed, resulting in a well-crafted CV and cover letter that maximizes the candidate's chances of securing an interview.
    """

workflow_agent = WorkflowAgent(
    model=llm,
    instructions=instructions,
    add_workflow_history=True,
    num_history_runs=5,
)

if __name__ == "__main__":
    workflow_agent.print_response(""" The company is Google and the role is a ui/ux designer,                                                                                                                                                                     ┃
┃ The hook is: What draws me to Google is your ability to turn complex technology into products that feel simple, useful and genuinely human at global scale. For a UI/UX Designer, that      ┃
┃ standard is especially compelling: designing experiences that are not only elegant and intuitive, but grounded in accessibility, clarity and user trust. I am excited by the   ┃
┃ opportunity to contribute to that kind of work — creating thoughtful, research-led interfaces that help millions of people move through digital products with ease and         ┃
┃ confidence.                                                                                                                                                                    ┃
┃          """,
        stream=True,
    )
