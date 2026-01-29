import sys
import os
from unittest.mock import MagicMock, patch
import pytest

# 1. Mock external dependencies BEFORE importing local modules
sys.modules["crewai"] = MagicMock()
sys.modules["crewai_tools"] = MagicMock()

# Define Mock classes to replace the MagicMocks for better verification
class MockAgent:
    def __init__(self, role, goal, backstory, llm=None, verbose=False, allow_delegation=False, tools=None):
        self.role = role
        self.goal = goal
        self.backstory = backstory
        self.llm = llm
        self.verbose = verbose
        self.allow_delegation = allow_delegation
        self.tools = tools or []

class MockTask:
    def __init__(self, description, expected_output, agent, context=None, output_file=None):
        self.description = description
        self.expected_output = expected_output
        self.agent = agent
        self.context = context
        self.output_file = output_file

class MockCrew:
    def __init__(self, agents, tasks, process):
        self.agents = agents
        self.tasks = tasks
        self.process = process

    def kickoff(self, inputs):
        return "Mock Success"

# Replace the mocks in the mock module
sys.modules["crewai"].Agent = MockAgent
sys.modules["crewai"].Task = MockTask
sys.modules["crewai"].Crew = MockCrew
sys.modules["crewai"].Process = MagicMock()
sys.modules["crewai"].LLM = MagicMock()

# Mock tool
class MockDirectoryReadTool:
    def __init__(self):
        pass

sys.modules["crewai_tools"].DirectoryReadTool = MockDirectoryReadTool

# Set dummy env var so agents.py initializes LLM (or attempts to)
os.environ["GEMINI_API_KEY"] = "dummy"

# Now import the project modules
# We need to make sure the current directory is in sys.path so we can import agents, tasks, crew
sys.path.append(os.getcwd())

import agents
import tasks
import crew

def test_agents_setup():
    assert agents.senior_engineer.role == "Principal Code Analyst"
    assert agents.blog_writer.role == "Lead Tech Content Strategist"
    assert isinstance(agents.senior_engineer, MockAgent)
    # Check if tools are assigned correctly
    assert len(agents.senior_engineer.tools) == 1
    assert isinstance(agents.senior_engineer.tools[0], MockDirectoryReadTool)

def test_tasks_setup():
    assert tasks.research_task.agent == agents.senior_engineer
    assert tasks.reporting_task.agent == agents.blog_writer
    assert isinstance(tasks.research_task, MockTask)
    assert tasks.reporting_task.context == [tasks.research_task]

def test_crew_main(capsys):
    # Mock sys.argv
    with patch("sys.argv", ["crew.py", "."]):
        crew.main()

    captured = capsys.readouterr()
    assert "Mock Success" in captured.out
