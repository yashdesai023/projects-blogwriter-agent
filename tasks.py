from crewai import Task
from agents import senior_engineer, blog_writer
import os
from dotenv import load_dotenv
load_dotenv()

research_task= Task(
    description="""
        Conduct a comprehensive analysis of the code located at the directory '{repo_path}'. Your report should identify the main technologies, the overall architecture, and the project's primary function. Be thorough and detailed in your technical breakdown.
    """,
    expected_output="""
        A detailed, multi-paragraph technical report formatted in markdown. The report must cover the project's purpose, languages, frameworks, and structure.
    """,
    agent=senior_engineer
)

reporting_task = Task(
    description="""
        Using the technical report provided, write an engaging and insightful blog post. The post should be easy to understand for a general developer audience. Make sure it has a catchy title, an introduction, a section on the tech stack, and a concluding paragraph.
    """,
    expected_output="""
        A complete blog post in markdown format, approximately 500-700 words long.
    """,
    agent=blog_writer,
    context=[research_task],
    #markdown=True,  # Enable markdown formatting for the final output
    output_file="./outputs/report.md"
)