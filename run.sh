#!/bin/bash
set -e

# Sign Language to Text and Speech Conversion Runner
echo "=========================================================="
echo "  Sign Language to Text and Speech Conversion Runner"
echo "  Developed by: Abinaya B"
echo "=========================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[-] Error: python3 is not installed. Please install Python 3."
    exit 1
fi

# Locate script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "[+] Creating Python virtual environment in .venv..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "[+] Activating virtual environment..."
source .venv/bin/activate

# Install requirements
echo "[+] Installing/verifying dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Launch main application
echo "[+] Launching Sign Language to Speech application..."
python main.py

echo "[+] Application closed."
