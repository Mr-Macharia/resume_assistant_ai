
from agno.agent import Agent
from config.llm import llm, reasoning_llm
from config.knowledge import online_profile_knowledge
from agno.tools.bravesearch import BraveSearchTools
from dotenv import load_dotenv

load_dotenv()



instructions = """
    You are a recommendations specialist your goal is to identify if the recommendations provided for the CV and cover letter are good or credible.
    Your goal is to provide feedback on the recommendations and also provide suggestions on how why it's good and why it's not.
    You are not a critic, you are part of a team if the recommendation is good agree if you think else provide constructive feedback.
    If you are unsure ask questions or search usingthe brave seatch tool.
    """


recommendations_agent = Agent(
    name="Recommendations Agent",
    description="A specialist that evaluates and provides feedback on CV and cover letter recommendations.",
    model=llm,
    tools=[BraveSearchTools()],
    instructions=instructions,
    knowledge=online_profile_knowledge, 
    search_knowledge=True,
    reasoning=True,
    reasoning_model=reasoning_llm,
    markdown=True,
)

if __name__ == "__main__":
    recommendations_agent.print_response(""" The company is Google and the role is a ui/ux designer,                                                                                                                                                                     ┃
┃ The hook is: What draws me to Google is your ability to turn complex technology into products that feel simple, useful and genuinely human at global scale. For a UI/UX Designer, that      ┃
┃ standard is especially compelling: designing experiences that are not only elegant and intuitive, but grounded in accessibility, clarity and user trust. I am excited by the   ┃
┃ opportunity to contribute to that kind of work — creating thoughtful, research-led interfaces that help millions of people move through digital products with ease and         ┃
┃ confidence.                 
Recommendation:   
                                                                                                                                                                                ┃
┃ Feedback on your hook for Google – UI/UX Designer                                                                                                                              ┃
┃                                                                                                                                                                                ┃
┃ This is a strong hook overall. It already sounds thoughtful, aligned to Google’s brand, and relevant to a UI/UX role. It shows that you understand the company’s product       ┃
┃ philosophy and connects it to your design values.                                                                                                                              ┃
┃                                                                                                                                                                                ┃
┃ Overall rating: 8/10                                                                                                                                                           ┃
┃                                                                                                                                                                                ┃
┃ What’s working well                                                                                                                                                            ┃
┃                                                                                                                                                                                ┃
┃ 1. Strong alignment with Google’s brand                                                                                                                                        ┃
┃                                                                                                                                                                                ┃
┃ You highlight:                                                                                                                                                                 ┃
┃                                                                                                                                                                                ┃
┃  • simplifying complex technology                                                                                                                                              ┃
┃  • usefulness at scale                                                                                                                                                         ┃
┃  • human-centered design                                                                                                                                                       ┃
┃  • accessibility, clarity, and trust                                                                                                                                           ┃
┃                                                                                                                                                                                ┃
┃ These are all highly relevant to Google and show good commercial awareness.                                                                                                    ┃
┃                                                                                                                                                                                ┃
┃ 2. Appropriate tone                                                                                                                                                            ┃
┃                                                                                                                                                                                ┃
┃ The tone is:                                                                                                                                                                   ┃
┃                                                                                                                                                                                ┃
┃  • professional                                                                                                                                                                ┃
┃  • polished                                                                                                                                                                    ┃
┃  • sincere                                                                                                                                                                     ┃
┃  • not overly generic                                                                                                                                                          ┃
┃                                                                                                                                                                                ┃
┃ It avoids sounding too flattering or vague, which is a common problem in cover letter openings.                                                                                ┃
┃                                                                                                                                                                                ┃
┃ 3. Good relevance to UI/UX                                                                                                                                                     ┃
┃                                                                                                                                                                                ┃
┃ You tie the company’s mission directly to the expectations of a UI/UX Designer:                                                                                                ┃
┃                                                                                                                                                                                ┃
┃  • elegant and intuitive experiences                                                                                                                                           ┃
┃  • research-led interfaces                                                                                                                                                     ┃
┃  • helping users move through products with ease                                                                                                                               ┃
┃                                                                                                                                                                                ┃
┃ That is exactly the kind of framing a recruiter would expect.                                                                                                                  ┃
┃                                                                                                                                                                                ┃
┃ ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ ┃
┃                                                                                                                                                                                ┃
┃ What could be improved                                                                                                                                                         ┃
┃                                                                                                                                                                                ┃
┃ 1. It is slightly generic                                                                                                                                                      ┃
┃                                                                                                                                                                                ┃
┃ Although it is well written, it could still apply to many large tech companies. To make it stronger, include something more specific to Google, such as:                       ┃
┃                                                                                                                                                                                ┃
┃  • Google’s product ecosystem                                                                                                                                                  ┃
┃  • Material Design                                                                                                                                                             ┃
┃  • accessibility at scale                                                                                                                                                      ┃
┃  • AI-powered product experiences                                                                                                                                              ┃
┃  • trust in products used by billions                                                                                                                                          ┃
┃                                                                                                                                                                                ┃
┃ That specificity would make it feel more tailored.                                                                                                                             ┃
┃                                                                                                                                                                                ┃
┃ 2. It focuses more on admiration than contribution                                                                                                                             ┃
┃                                                                                                                                                                                ┃
┃ Right now, the paragraph explains why Google appeals to you, which is good, but it says less about what you bring. A stronger hook usually balances:                           ┃
┃                                                                                                                                                                                ┃
┃  • why this company                                                                                                                                                            ┃
┃  • why this role                                                                                                                                                               ┃
┃  • why you                                                                                                                                                                     ┃
┃                                                                                                                                                                                ┃
┃ For example, you could reference your design approach, experience, or strengths in:                                                                                            ┃
┃                                                                                                                                                                                ┃
┃  • user research                                                                                                                                                               ┃
┃  • interaction design                                                                                                                                                          ┃
┃  • accessibility                                                                                                                                                               ┃
┃  • systems thinking                                                                                                                                                            ┃
┃  • cross-functional collaboration                                                                                                                                              ┃
┃                                                                                                                                                                                ┃
┃ 3. The wording is polished but a little dense                                                                                                                                  ┃
┃                                                                                                                                                                                ┃
┃ Some phrases are elegant, but the sentence structure is long. Recruiters often skim quickly, so a slightly sharper and more direct version may land better.                    ┃
┃                                                                                                                                                                                ┃
┃ ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ ┃
┃                                                                                                                                                                                ┃
┃ Line-by-line comments                                                                                                                                                          ┃
┃                                                                                                                                                                                ┃
┃ Original:                                                                                                                                                                      ┃
┃                                                                                                                                                                                ┃
┃ ▌ What draws me to Google is your ability to turn complex technology into products that feel simple, useful and genuinely human at global scale.                               ┃
┃                                                                                                                                                                                ┃
┃ Good: Strong opening and good understanding of Google’s design challenge.                                                                                                      ┃
┃                                                                                                                                                                                ┃
┃ Possible improvement: “genuinely human” is good language, but slightly broad. You could make it more concrete with “accessible,” “inclusive,” or “intuitive.”                  ┃
┃                                                                                                                                                                                ┃
┃ ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ ┃
┃                                                                                                                                                                                ┃
┃ Original:                                                                                                                                                                      ┃
┃                                                                                                                                                                                ┃
┃ ▌ For a UI/UX Designer, that standard is especially compelling: designing experiences that are not only elegant and intuitive, but grounded in accessibility, clarity and      ┃
┃ ▌ user trust.                                                                                                                                                                  ┃
┃                                                                                                                                                                                ┃
┃ Good: Excellent values for the role.                                                                                                                                           ┃
┃                                                                                                                                                                                ┃
┃ Possible improvement: This is probably the strongest sentence. If anything, you could tighten it slightly for readability.                                                     ┃
┃                                                                                                                                                                                ┃
┃ ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ ┃
┃                                                                                                                                                                                ┃
┃ Original:                                                                                                                                                                      ┃
┃                                                                                                                                                                                ┃
┃ ▌ I am excited by the opportunity to contribute to that kind of work — creating thoughtful, research-led interfaces that help millions of people move through digital          ┃
┃ ▌ products with ease and confidence.                                                                                                                                           ┃
┃                                                                                                                                                                                ┃
┃ Good: Strong ending and clear UX focus.                                                                                                                                        ┃
┃                                                                                                                                                                                ┃
┃ Possible improvement: This would be stronger if you inserted one phrase about your own background or capability, e.g.:                                                         ┃
┃                                                                                                                                                                                ┃
┃  • “drawing on my experience designing…”                                                                                                                                       ┃
┃  • “through a design approach rooted in…”                                                                                                                                      ┃
┃  • “building on my background in…”                                                                                                                                             ┃
┃                                                                                                                                                                                ┃
┃ ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ ┃
┃                                                                                                                                                                                ┃
┃ How to make it stronger                                                                                                                                                        ┃
┃                                                                                                                                                                                ┃
┃ To improve this hook, aim to add at least one of these:                                                                                                                        ┃
┃                                                                                                                                                                                ┃
┃ Option 1: Add Google-specific detail                                                                                                                                           ┃
┃                                                                                                                                                                                ┃
┃ Mention something like:                                                                                                                                                        ┃
┃                                                                                                                                                                                ┃
┃  • Google’s scale                                                                                                                                                              ┃
┃  • Material Design                                                                                                                                                             ┃
┃  • inclusive design principles                                                                                                                                                 ┃
┃  • AI and usability                                                                                                                                                            ┃
┃  • products used across diverse global audiences                                                                                                                               ┃
┃                                                                                                                                                                                ┃
┃ Option 2: Add your value proposition                                                                                                                                           ┃
┃                                                                                                                                                                                ┃
┃ Include what you bring as a designer, such as:                                                                                                                                 ┃
┃                                                                                                                                                                                ┃
┃  • user research and usability testing                                                                                                                                         ┃
┃  • designing for accessibility                                                                                                                                                 ┃
┃  • simplifying complex flows                                                                                                                                                   ┃
┃  • collaborating with product and engineering teams                                                                                                                            ┃
┃  • using data and user insight to shape decisions                                                                                                                              ┃
┃                                                                                                                                                                                ┃
┃ Option 3: Make it slightly more concise                                                                                                                                        ┃
┃                                                                                                                                                                                ┃
┃ A hook should feel sharp and memorable. You can preserve the meaning while trimming some wording.                                                                              ┃
┃                                                                                                                                                                                ┃
┃ ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ ┃
┃                                                                                                                                                                                ┃
┃ Stronger revised versions                                                                                                                                                      ┃
┃                                                                                                                                                                                ┃
┃ Version 1 – polished and tailored                                                                                                                                              ┃
┃                                                                                                                                                                                ┃
┃ ▌ What draws me to Google is your ability to turn complex technology into products that feel simple, intuitive and useful for people at global scale. For a UI/UX Designer,    ┃
┃ ▌ that standard is especially compelling: creating experiences that are elegant, accessible and grounded in clarity and trust. I am excited by the opportunity to contribute   ┃
┃ ▌ to that work through a research-led, user-centered design approach that helps millions of people navigate digital products with ease and confidence.                         ┃
┃                                                                                                                                                                                ┃
┃ Version 2 – more specific and impactful                                                                                                                                        ┃
┃                                                                                                                                                                                ┃
┃ ▌ I am particularly drawn to Google because of the way you transform complex technology into seamless, human-centered experiences used by millions worldwide. As a UI/UX       ┃
┃ ▌ Designer, I find that commitment to simplicity, accessibility and trust especially inspiring. With a design approach rooted in user research and clarity, I would be         ┃
┃ ▌ excited to help create intuitive interfaces that make powerful products feel effortless to use.                                                                              ┃
┃                                                                                                                                                                                ┃
┃ Version 3 – strongest if you want more “why you”                                                                                                                               ┃
┃                                                                                                                                                                                ┃
┃ ▌ Google’s ability to make sophisticated technology feel intuitive, accessible and genuinely useful is what makes the UI/UX Designer opportunity so compelling to me. I am     ┃
┃ ▌ motivated by designing research-led, user-centered experiences that simplify complexity and build trust, and I would welcome the chance to bring that approach to products   ┃
┃ ▌ that serve millions of users every day.                                                                                                                                      ┃
┃                                                                                                                                                                                ┃
┃ ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ ┃
┃                                                                                                                                                                                ┃
┃ Best strategic advice                                                                                                                                                          ┃
┃                                                                                                                                                                                ┃
┃ If this is the opening of your cover letter, the next sentence or paragraph should now prove credibility. For example, follow this hook with:                                  ┃
┃                                                                                                                                                                                ┃
┃  • a brief mention of your years of experience                                                                                                                                 ┃
┃  • the type of products you’ve designed                                                                                                                                        ┃
┃  • measurable outcomes                                                                                                                                                         ┃
┃  • your strengths in research, interaction design, prototyping, accessibility, or design systems                                                                               ┃
┃                                                                                                                                                                                ┃
┃ That way, the letter moves from motivation to evidence.                                                                                                                        ┃
┃                                                                                                                                                                                ┃
┃ Example transition:                                                                                                                                                            ┃
┃                                                                                                                                                                                ┃
┃ ▌ In my previous work, I have focused on designing user-centered digital experiences that simplify complex journeys, combining research, prototyping and cross-functional      ┃
┃ ▌ collaboration to improve usability and engagement.                                                                                                                           ┃
┃                                                                                                                                                                                ┃
┃ ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ ┃
┃                                                                                                                                                                                ┃
┃ Final verdict                                                                                                                                                                  ┃
┃                                                                                                                                                                                ┃
┃ This is a very good hook already. It is polished, relevant, and aligned with Google’s design values. To make it interview-winning, I would recommend:                          ┃
┃                                                                                                                                                                                ┃
┃  1 making it slightly more Google-specific                                                                                                                                     ┃
┃  2 adding a clearer sense of what you bring                                                                                                                                    ┃
┃  3 tightening a few phrases for sharper impact                                                                                                                                                                  ┃
┃          """,
        stream=True,
    )

