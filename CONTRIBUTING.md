# Contributing to Agentic AI Demo

## Development Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd agentic-ai-masterclass-demo
```

2. **Create virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure AWS credentials**
```bash
aws configure
```

## Development Workflow

### Local Development
- Use `agent.py` and `agent_cost.py` for local testing
- Test changes before deploying to production

### Production Deployment
- Use `agent_prod.py` and `agent_cost_prod.py` for AWS deployment
- Deploy with: `bedrock-agentcore deploy --agent <agent_name>`

## IAM Permissions Required

For cost analysis agents, ensure your AWS role has:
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

## Code Style

- Follow PEP 8 guidelines
- Keep functions focused and minimal
- Add docstrings to all functions
- Use type hints where appropriate

## Testing

Test local agents:
```bash
python agent.py
python agent_cost.py
```

Test production agents:
```bash
bedrock-agentcore invoke --agent agent_prod --payload '{"prompt": "test"}'
bedrock-agentcore invoke --agent agent_cost_prod --payload '{"prompt": "test"}'
```

## Pull Request Process

1. Create a feature branch
2. Make your changes
3. Test locally and in production
4. Submit PR with clear description
5. Ensure all tests pass

## Questions?

Open an issue for any questions or concerns.
