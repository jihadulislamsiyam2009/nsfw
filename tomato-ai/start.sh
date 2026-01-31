#!/bin/bash

echo "🍅 Starting Tomato AI..."

if command -v docker &> /dev/null && command -v docker-compose &> /dev/null; then
    echo "Starting with Docker Compose..."
    docker-compose up -d
    echo "✅ Services started!"
    echo "  Frontend: http://localhost:3000"
    echo "  Backend API: http://localhost:8000"
    echo "  API Docs: http://localhost:8000/docs"
    echo "  RabbitMQ Management: http://localhost:15672 (guest/guest)"
else
    echo "Docker not found. Starting services manually..."
    
    echo "Starting PostgreSQL..."
    if ! pg_isready -U postgres > /dev/null 2>&1; then
        pg_ctl -D /usr/local/var/postgres start
    fi
    
    echo "Starting Redis..."
    redis-server --daemonize yes
    
    echo "Starting RabbitMQ..."
    rabbitmq-server -detached
    
    echo "Starting Celery Worker..."
    cd backend
    source ../venv/bin/activate
    celery -A workers.celery_app worker -Q photo_processing,video_processing -l info &
    
    echo "Starting Backend..."
    uvicorn main:app --host 0.0.0.0 --port 8000 --reload &
    
    echo "Starting Frontend..."
    cd ../frontend
    npm run dev &
    
    echo "✅ All services started!"
fi
