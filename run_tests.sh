#!/usr/bin/env bash

if ! python -m pytest --version > /dev/null 2>&1; then
    echo "Error: pytest not found. Run: pip install -r requirements.txt"
    exit 1
fi

if [ -z "$1" ]; then
    echo "Running all tests..."
    python -m pytest tests/ -v
else
    FILE=$(ls tests/test_task_0${1}_*.py 2>/dev/null | head -n 1)
    if [ -z "$FILE" ]; then
        echo "Error: No test file found for task number '$1'"
        exit 1
    fi
    echo "Running tests for task $1 ($FILE)..."
    python -m pytest "$FILE" -v
fi
