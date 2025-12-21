import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM

load_dotenv()

# Use Groq
llm = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY")
)

agent = Agent(
    role="Test Agent",
    goal="Say hello",
    backstory="You are a friendly test agent.",
    llm=llm,
    verbose=False
)

task = Task(
    description="Say 'Hello, I am working with Groq!'",
    expected_output="The greeting message",
    agent=agent
)

crew = Crew(
    agents=[agent],
    tasks=[task],
    verbose=False
)

try:
    print("Running crew...")
    result = crew.kickoff()
    print("Crew finished!")
    print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
