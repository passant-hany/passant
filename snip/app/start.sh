#!/bin/bash
# start.sh — located in snip/app/

set -e

# Move to this script's own directory (snip/app/) regardless of where it's called from
cd "$(dirname "$0")"

echo "Checking virtual environment..."
if [ -d "venv" ]; then
    VENV_PYTHON_VERSION=$(venv/bin/python3 --version 2>&1)
    if [[ "$VENV_PYTHON_VERSION" != *"3.12"* ]]; then
        echo "Existing venv uses wrong Python version ($VENV_PYTHON_VERSION). Rebuilding..."
        rm -rf venv
        python3.12 -m venv venv
    fi
else
    echo "Creating virtual environment..."
    python3.12 -m venv venv
fi

source venv/bin/activate

echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "Starting Snip API on http://0.0.0.0:8000 ..."
cd ..   # move up to snip/ so "app.main:app" resolves correctly
python3 -m uvicorn app.main:app --host 0.0.0.0 --reload
