from crewai import Crew, Process
from agents import senior_engineer, blog_writer
from tasks import research_task, reporting_task
from langchain_google_genai import GoogleGenerativeAIEmbeddings

# ... your agent and task imports ...
crew = Crew(
    agents=[senior_engineer,blog_writer],
    tasks=[research_task,reporting_task],
    process=Process.sequential,
)

result=crew.kickoff(inputs={'repo_path':'E:\Private\AI-PROJECTS-PORTFOLIO-DOCS-ASSETS\ALL-PROJECTS-PACKAGES\chatbot-project\Medical-chatbot-ai'})
print(result)
#