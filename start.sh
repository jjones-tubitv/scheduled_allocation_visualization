#!/bin/bash
# Quick Start Script for Experiment Allocation Visualizer

echo "╔═══════════════════════════════════════════════════════════╗"
echo "║  Starting Schedule and Phase Allocation Tool...           ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 to continue."
    exit 1
fi

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# Change to the script directory
cd "$SCRIPT_DIR"

# Check if CSV file exists
if [ ! -f "Example Statsig Scheduling Phases - Sheet1.csv" ]; then
    echo "⚠️  Warning: CSV file not found!"
    echo "   Expected: Example Statsig Scheduling Phases - Sheet1.csv"
    echo ""
fi

# Start the server
echo "🚀 Starting server..."
echo ""

# Default: local CSV data. Use --statsig to hit the Statsig API.
if [ "$1" = "--statsig" ]; then
    echo "🔴 Running in STATSIG mode (using Statsig API)"
    echo ""
    
    # Check if API key is set
    if [ -z "$STATSIG_CONSOLE_API_KEY" ]; then
        echo "⚠️  WARNING: STATSIG_CONSOLE_API_KEY not set!"
        echo "   Set it with: export STATSIG_CONSOLE_API_KEY='your-key'"
        echo ""
        read -p "Continue anyway? (y/n) " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            exit 1
        fi
    fi
    
    python3 serve_visualizer.py --statsig
else
    echo "📊 Running in LOCAL mode (using CSV files)"
    python3 serve_visualizer.py
fi

