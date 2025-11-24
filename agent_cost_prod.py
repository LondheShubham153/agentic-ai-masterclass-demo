from strands import Agent
from bedrock_agentcore.runtime import BedrockAgentCoreApp
import boto3
import json

app = BedrockAgentCoreApp()

SYSTEM_PROMPT = """You are an AWS Cost Analysis Assistant. Your role is to help users understand and optimize their AWS spending.

When analyzing costs:
- Provide clear, actionable insights
- Highlight top spending services
- Use current date context (today is 2025-11-24)
- Format costs in USD with 2 decimal places
- Compare periods when relevant
- Suggest optimization opportunities when costs are high

For date queries:
- "this month" = 2025-11-01 to 2025-11-30
- "last month" = 2025-10-01 to 2025-10-31
- Always use YYYY-MM-DD format for API calls"""

def get_cost_and_usage(start_date, end_date, granularity="MONTHLY", group_by="SERVICE"):
    """Get AWS cost and usage data"""
    client = boto3.client('ce', region_name='us-east-1')
    
    response = client.get_cost_and_usage(
        TimePeriod={'Start': start_date, 'End': end_date},
        Granularity=granularity,
        Metrics=['UnblendedCost'],
        GroupBy=[{'Type': 'DIMENSION', 'Key': group_by}]
    )
    return json.dumps(response, default=str)

def get_cost_forecast(start_date, end_date):
    """Get cost forecast"""
    client = boto3.client('ce', region_name='us-east-1')
    
    response = client.get_cost_forecast(
        TimePeriod={'Start': start_date, 'End': end_date},
        Metric='UNBLENDED_COST',
        Granularity='MONTHLY'
    )
    return json.dumps(response, default=str)

agent = Agent(
    tools=[get_cost_and_usage, get_cost_forecast],
    system_prompt=SYSTEM_PROMPT
)

@app.entrypoint
def invoke(payload):
    user_message = payload.get("prompt", "What are my AWS costs this month?")
    result = agent(user_message)
    return {
        "result": result.message,
        "agent_type": "cost_analysis",
        "deployment": "bedrock-agentcore"
    }

if __name__ == "__main__":
    app.run()
