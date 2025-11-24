from strands import Agent
from strands_tools import http_request

agent = Agent(tools=[http_request])

print("Simple Strands Agent - Local Development")
print("Type 'quit' to exit\n")

while True:
    task = input("You: ")
    if task.lower() in ["quit", "exit"]:
        break
    result = agent(task)
    print(f"Agent: {result.message}\n")