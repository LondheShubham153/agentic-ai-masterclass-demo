# Agentic AI Masterclass Demo

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13+](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![AWS Bedrock](https://img.shields.io/badge/AWS-Bedrock-orange.svg)](https://aws.amazon.com/bedrock/)

This project demonstrates two approaches to building AI agents with AWS Bedrock - local development and production deployment.

## Quick Start

```bash
# Clone and setup
git clone <repository-url>
cd agentic-ai-masterclass-demo
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Configure AWS
aws configure

# Run local agent
python agent_cost.py
```

## Table of Contents
- [Agents](#agents)
- [Setup](#setup)
- [Usage](#usage)
- [Key Differences](#key-differences)
- [IAM Permissions](#iam-permissions)
- [Contributing](#contributing)

## Agents

### 1. Basic HTTP Agent (agent.py / agent_prod.py)
Simple agent with HTTP request capabilities for web interactions.

### 2. Cost Analysis Agent (agent_cost.py / agent_cost_prod.py)
DevOps-focused agent for AWS cost analysis and optimization.

## Files

### agent.py - Simple Strands Agent
A basic agent that runs locally on your machine. Good for development and testing.

**Features:**
- Runs entirely on local machine
- Simple interactive CLI
- HTTP request capabilities
- Fast iteration during development

**Run:**
```bash
python agent.py
```

### agent_prod.py - Production Agent with Bedrock AgentCore
A production-ready agent deployed to AWS using Bedrock AgentCore.

**Features:**
- Deployed to AWS infrastructure
- Scalable and managed runtime
- Built-in observability and monitoring
- Memory persistence across sessions
- Production-grade security and IAM

**Deploy:**
```bash
agentcore configure --entrypoint agent_prod.py
agentcore launch
```

**Test:**
```bash
agentcore invoke '{"prompt": "Check https://api.github.com status"}'
```

### agent_cost.py - Cost Analysis Agent (Local)
DevOps agent for AWS cost analysis running locally.

**Features:**
- Query current month costs by service
- Get cost forecasts
- Compare spending across time periods
- Analyze cost trends
- AWS Cost Explorer integration

**Run:**
```bash
python agent_cost.py
```

**Example queries:**
- "What are my AWS costs this month?"
- "Show me costs by service for November 2025"
- "Forecast my costs for next month"
- "What's my EC2 spending?"

### agent_cost_prod.py - Cost Analysis Agent (Production)
Production-ready cost analysis agent with Bedrock AgentCore.

**Deploy:**
```bash
agentcore configure --entrypoint agent_cost_prod.py
agentcore launch
```

**Test:**
```bash
agentcore invoke '{"prompt": "What are my top 5 AWS services by cost this month?"}'
```

## Key Differences

| Feature | Local (agent.py) | Production (agent_prod.py) |
|---------|----------|---------------|
| Runtime | Local machine | AWS Bedrock AgentCore |
| Deployment | None needed | Automated via CLI |
| Scaling | Single process | Auto-scaling |
| Memory | Session only | Persistent across invocations |
| Monitoring | None | CloudWatch integration |
| Cost | Local compute | Pay per invocation |

## IAM Permissions

For cost analysis agents, add this policy to your execution role:

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": [
      "ce:GetCostAndUsage",
      "ce:GetCostForecast",
      "ce:GetDimensionValues",
      "ce:GetTags"
    ],
    "Resource": "*"
  }]
}
```

Apply to production agent role:
```bash
aws iam put-role-policy \
  --role-name <your-execution-role> \
  --policy-name CostExplorerAccess \
  --policy-document file://cost-policy.json
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**For cost analysis agents, ensure AWS credentials are configured:**
```bash
aws configure
```

The cost analysis agent requires IAM permissions for Cost Explorer:
- `ce:GetCostAndUsage`
- `ce:GetCostForecast`

## Use Cases

**Use local agents (agent.py, agent_cost.py) when:**
- Developing and testing locally
- Quick prototyping
- Learning agent concepts
- Running ad-hoc queries

**Use production agents (agent_prod.py, agent_cost_prod.py) when:**
- Deploying to production
- Need scalability and reliability
- Want managed infrastructure
- Require observability and monitoring
- Building automated workflows
