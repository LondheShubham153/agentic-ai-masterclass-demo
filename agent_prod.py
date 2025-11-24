from strands import Agent
from strands_tools import http_request
from bedrock_agentcore.runtime import BedrockAgentCoreApp

app = BedrockAgentCoreApp()

agent = Agent(tools=[http_request])

@app.entrypoint
def invoke(payload):
    user_message = payload.get("prompt", "Hello")
    result = agent(user_message)
    return {
        "result": result.message,
        "model": "claude-3-5-sonnet",
        "deployment": "bedrock-agentcore"
    }

if __name__ == "__main__":
    app.run()