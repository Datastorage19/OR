#!/bin/bash
echo "Starting TBR Logistics Backend Server..."
echo ""
echo "Make sure you have installed Python dependencies:"
echo "  pip install -r requirements.txt"
echo ""
cd "$(dirname "$0")"
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

