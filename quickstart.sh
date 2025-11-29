#!/bin/bash
# Goodboss Quick Start Script

echo "🤖 Goodboss - AI District Manager Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or later."
    exit 1
fi

echo "✅ Python 3 found"

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ .env file not found. Please create one with your OPENAI_API_KEY."
    echo "   See .env.example for the format."
    exit 1
fi

echo "✅ .env file found"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo ""
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment and install dependencies
echo ""
echo "📦 Installing dependencies..."
source venv/bin/activate
pip install -q -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed"

# Check if Goodboss is already deployed
if [ -f goodboss_deployment.json ]; then
    echo ""
    echo "📋 Goodboss is already deployed!"
    
    # Extract assistant ID
    ASSISTANT_ID=$(python3 -c "import json; print(json.load(open('goodboss_deployment.json'))['assistant_id'])")
    
    echo "   Assistant ID: $ASSISTANT_ID"
    echo ""
    echo "What would you like to do?"
    echo "  1) Start interactive mode (talk to Goodboss)"
    echo "  2) Run test scenarios"
    echo "  3) Update Goodboss (refresh knowledge)"
    echo "  4) Deploy new instance"
    echo ""
    read -p "Choice (1-4): " choice
    
    case $choice in
        1)
            echo ""
            echo "🚀 Starting interactive mode..."
            source venv/bin/activate
            python3 goodboss_interface.py --mode interactive
            ;;
        2)
            echo ""
            echo "🧪 Running test scenarios..."
            source venv/bin/activate
            python3 goodboss_interface.py --mode examples
            python3 goodboss_interface.py --mode batch --scenarios example_scenarios.json
            ;;
        3)
            echo ""
            echo "🔄 Updating Goodboss..."
            source venv/bin/activate
            python3 deploy_goodboss.py update --assistant-id "$ASSISTANT_ID"
            ;;
        4)
            echo ""
            echo "🆕 Deploying new instance..."
            source venv/bin/activate
            python3 deploy_goodboss.py create
            ;;
        *)
            echo "Invalid choice. Exiting."
            exit 1
            ;;
    esac
else
    echo ""
    echo "🆕 Goodboss is not deployed yet. Let's deploy it now!"
    echo ""
    read -p "Press Enter to continue or Ctrl+C to cancel..."
    echo ""
    
    source venv/bin/activate
    python3 deploy_goodboss.py create
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "🎉 Success! Goodboss is ready."
        echo ""
        echo "Next steps:"
        echo "  - Run: python3 goodboss_interface.py --mode interactive"
        echo "  - Or just run: ./quickstart.sh again"
    else
        echo ""
        echo "❌ Deployment failed. Check the error above."
        exit 1
    fi
fi

