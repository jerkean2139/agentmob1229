#!/bin/bash

echo "🚀 Starting Vybekoderz Fix-It Pro..."
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

# Check if Prometheus clone exists
if [ ! -d "/home/user/prometheus-clone" ]; then
    echo "⚠️  Prometheus engine not found at /home/user/prometheus-clone"
    echo "Cloning Prometheus repository..."
    git clone https://github.com/jerkean2139/Prometheus.git /home/user/prometheus-clone
fi

# Check if .env exists
if [ ! -f "backend/.env" ]; then
    echo "⚠️  Backend .env file not found"
    echo "Creating from .env.example..."
    cp backend/.env.example backend/.env
    echo "⚠️  Please edit backend/.env with your API keys before continuing"
    exit 1
fi

# Start Docker Compose services
echo "📦 Starting Docker services..."
docker-compose -f docker-compose.fixitpro.yml up -d

# Wait for services to be healthy
echo "⏳ Waiting for services to be ready..."
sleep 10

# Check if backend is ready
echo "🔍 Checking backend health..."
for i in {1..30}; do
    if curl -f http://localhost:8000/health > /dev/null 2>&1; then
        echo "✅ Backend is ready!"
        break
    fi
    if [ $i -eq 30 ]; then
        echo "❌ Backend failed to start. Check logs with:"
        echo "   docker-compose -f docker-compose.fixitpro.yml logs backend"
        exit 1
    fi
    sleep 2
done

# Run database migrations
echo "🗄️  Running database migrations..."
docker-compose -f docker-compose.fixitpro.yml exec -T backend alembic upgrade head

echo ""
echo "✅ Vybekoderz Fix-It Pro is running!"
echo ""
echo "🌐 Access the application:"
echo "   Frontend:    http://localhost:5173/fixitpro/auth"
echo "   Backend API: http://localhost:8000"
echo "   API Docs:    http://localhost:8000/docs"
echo "   Neo4j:       http://localhost:7474 (user: neo4j, pass: changeme123)"
echo ""
echo "📝 View logs:"
echo "   docker-compose -f docker-compose.fixitpro.yml logs -f"
echo ""
echo "🛑 Stop services:"
echo "   docker-compose -f docker-compose.fixitpro.yml down"
echo ""
