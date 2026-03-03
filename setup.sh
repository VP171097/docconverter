#!/bin/bash
# Setup script for DocConverter

echo "🚀 DocConverter Setup"
echo "===================="

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.11+"
    exit 1
fi

echo "✅ Python found: $(python3 --version)"

# Check venv
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r web_tool/requirements.txt

# Check LibreOffice
if ! command -v soffice &> /dev/null; then
    echo "⚠️  LibreOffice not found. Please install:"
    echo "   • Windows: Download from https://www.libreoffice.org/download/"
    echo "   • macOS: brew install libreoffice"
    echo "   • Linux: sudo apt-get install libreoffice"
else
    echo "✅ LibreOffice found"
fi

echo ""
echo "✨ Setup complete!"
echo ""
echo "To start the server, run:"
echo "  source venv/bin/activate  # or ./venv/Scripts/activate on Windows"
echo "  python web_tool/app.py"
echo ""
echo "Then open: http://localhost:5000"
