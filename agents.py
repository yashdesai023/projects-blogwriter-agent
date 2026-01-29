from crewai import Agent, LLM
import os
from dotenv import load_dotenv
from tools import tool

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY:
    llm = LLM(
        model="gemini/gemini-2.0-flash",
        temperature=0.7,
    )
else:
    print("Warning: GEMINI_API_KEY not set. LLM will not be initialized.")
    llm = None

# from langchain_google_genai import ChatGoogleGenerativeAI

# llm= ChatGoogleGenerativeAI(
#     model="gemini/gemini-1.5-flash",
#     temperature = 0.4,
#     verbose=True,
#     google_api_key=os.getenv("GOOGLE_API_KEY")
    
# )

senior_engineer = Agent(
    role="Principal Code Analyst",
    goal="To meticulously analyze the provided codebase, identifying its core purpose, key technologies, architectural patterns, and potential areas for improvement. Your output must be a comprehensive technical summary for a fellow developer.",
    backstory="You are a seasoned software architect with over 15 years of experience building and scaling complex systems. With a keen eye for detail and a deep understanding of multiple programming languages and cloud-native architectures, you excel at reverse-engineering projects. You can quickly grasp the essence of a codebase, understand its strengths and weaknesses, and communicate your findings in a clear, structured manner. Your analysis is trusted by engineering teams to provide an unbiased and thorough technical overview.",
    llm=llm,
    verbose=True,
    allow_delegation=True,
    tools=[tool]
)

blog_writer= Agent(
    role="Lead Tech Content Strategist",
    goal="To transform a dense technical analysis of a software project into an engaging, insightful, and easy-to-understand blog post. The content should be tailored for a broad audience, from junior developers to tech enthusiasts, highlighting the project's value and innovation.",
    backstory="You are a renowned tech journalist and content creator with a passion for storytelling. You have a unique talent for bridging the gap between highly technical concepts and a wider audience. Your writing is known for its clarity, engaging tone, and ability to make complex software projects sound exciting and accessible. You are an expert at structuring content with catchy headlines, clear explanations, and compelling narratives that drive community engagement and adoption.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)
