#!/bin/bash

echo "🍅 Setting up Tomato AI..."

if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "✅ .env file created. Please update it with your configuration."
else
    echo "✅ .env file already exists."
fi

if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created."
fi

echo "Installing backend dependencies..."
cd backend
source ../venv/bin/activate
pip install -r requirements.txt
cd ..

echo "Installing frontend dependencies..."
cd frontend
npm install
cd ..

echo "🍅 Tomato AI setup complete!"
echo ""
echo "To start the application:"
echo "  Backend: cd backend && source ../venv/bin/activate && uvicorn main:app --reload"
echo "  Frontend: cd frontend && npm run dev"
echo "  With Docker: docker-compose up -d"
