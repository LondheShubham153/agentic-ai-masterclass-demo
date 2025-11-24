#!/bin/bash

echo "🚀 Setting up Agentic AI Masterclass Demo..."

# Create virtual environment
echo "📦 Creating virtual environment..."
python -m venv .venv

# Activate virtual environment
echo "✅ Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Check AWS credentials
echo "🔐 Checking AWS credentials..."
if aws sts get-caller-identity &>/dev/null; then
    echo "✅ AWS credentials configured"
else
    echo "⚠️  AWS credentials not configured. Run: aws configure"
fi

echo ""
echo "✨ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Activate venv: source .venv/bin/activate"
echo "  2. Run local agent: python agent_cost.py"
echo "  3. Deploy to prod: bedrock-agentcore deploy --agent agent_cost_prod"
