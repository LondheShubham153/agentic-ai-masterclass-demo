.PHONY: help setup clean test deploy-prod deploy-cost

help:
	@echo "Available commands:"
	@echo "  make setup        - Create venv and install dependencies"
	@echo "  make clean        - Remove venv and cache files"
	@echo "  make test-local   - Run local agents"
	@echo "  make deploy-prod  - Deploy production agent"
	@echo "  make deploy-cost  - Deploy cost analysis agent"

setup:
	python -m venv .venv
	.venv/bin/pip install -r requirements.txt
	@echo "Setup complete! Activate with: source .venv/bin/activate"

clean:
	rm -rf .venv __pycache__ *.pyc .bedrock_agentcore/

test-local:
	@echo "Testing local agents..."
	python agent.py

deploy-prod:
	bedrock-agentcore deploy --agent agent_prod

deploy-cost:
	bedrock-agentcore deploy --agent agent_cost_prod
