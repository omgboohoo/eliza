#!/bin/bash

# ELIZA Setup and Run Script

set -e  # Exit on error

VENV_DIR="venv"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=========================================="
echo "ELIZA - Setup and Run"
echo "=========================================="
echo

# Create virtual environment if it doesn't exist
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
    echo "Virtual environment created!"
else
    echo "Virtual environment already exists."
fi

echo

# Activate virtual environment
echo "Activating virtual environment..."
source "$VENV_DIR/bin/activate"

echo "Virtual environment activated!"
echo "Python: $(which python)"
echo "Python version: $(python --version)"
echo

# Upgrade pip (optional but recommended)
echo "Upgrading pip..."
python -m pip install --upgrade pip --quiet

echo
echo "=========================================="
echo "Starting ELIZA..."
echo "=========================================="
echo

# Run ELIZA
python eliza.py

# Deactivate virtual environment when script exits
deactivate

