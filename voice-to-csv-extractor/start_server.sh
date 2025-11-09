#!/bin/bash

# Start Server Script for Voice to CSV Extractor

echo "=========================================="
echo "Voice to CSV Extractor - Starting Server"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Check if dependencies are installed
if ! python3 -c "import flask" 2>/dev/null; then
    echo "Installing dependencies..."
    python3 -m pip install -r requirements.txt --user
fi

echo "Starting web server..."
echo "Access the application at: http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo "=========================================="
echo ""

python3 web_server.py
