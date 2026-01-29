import argparse
from crewai import Crew, Process
from agents import senior_engineer, blog_writer
from tasks import research_task, reporting_task

def main():
    parser = argparse.ArgumentParser(description='Run the CrewAI agents to analyze a repository.')
    parser.add_argument('repo_path', nargs='?', default='.', help='Path to the repository to analyze (default: current directory)')
    args = parser.parse_args()

    crew = Crew(
        agents=[senior_engineer, blog_writer],
        tasks=[research_task, reporting_task],
        process=Process.sequential,
    )

    result = crew.kickoff(inputs={'repo_path': args.repo_path})
    print(result)

if __name__ == "__main__":
    main()
