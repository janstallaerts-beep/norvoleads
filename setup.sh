#!/bin/bash

echo "🚀 Norvo Lead Scraper Setup"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

echo "✅ Python found: $(python3 --version)"
echo ""

# Create venv
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate venv
source venv/Scripts/activate 2>/dev/null || source venv/bin/activate

echo "✅ Virtual environment created"
echo ""

# Install requirements
echo "📥 Installing dependencies..."
pip install -r requirements.txt -q

echo "✅ Dependencies installed"
echo ""

# Check .env
if [ ! -f .env ]; then
    echo "⚠️  .env not found. Creating template..."
    cp .env.template .env 2>/dev/null || echo 'ANTHROPIC_API_KEY=your-key-here' > .env
    echo "📝 Edit .env and add your ANTHROPIC_API_KEY"
else
    echo "✅ .env found"
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env and add your API key"
echo "2. Run: python agent.py"
echo ""
