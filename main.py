from agno.os import AgentOS
from config.knowledge import db
from teams.cv_team import cv_team


cv_agent_os = AgentOS(
    name="Job Application Agent",
    db=db,
    teams=[cv_team]
)

app = cv_agent_os.get_app()

if __name__ == "__main__":
    cv_agent_os.serve(app=app, reload=True)