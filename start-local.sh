#!/bin/bash

echo "🚀 Starting Vybekoderz Fix-It Pro Locally..."
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo -e "${RED}❌ Docker is not running!${NC}"
    echo "Please start Docker Desktop and try again."
    exit 1
fi

echo -e "${GREEN}✅ Docker is running${NC}"

# Check if .env exists
if [ ! -f "backend/.env" ]; then
    echo -e "${YELLOW}⚠️  Creating backend/.env from example...${NC}"
    cp backend/.env.example backend/.env
    echo ""
    echo -e "${YELLOW}⚠️  IMPORTANT: You need to add an AI API key!${NC}"
    echo ""
    echo "Edit backend/.env and add ONE of these:"
    echo "  - GEMINI_API_KEY=... (Recommended - Free tier available!)"
    echo "  - OPENAI_API_KEY=sk-..."
    echo "  - ANTHROPIC_API_KEY=sk-ant-..."
    echo ""
    echo "Get your API key from:"
    echo "  - Gemini (Recommended): https://aistudio.google.com/app/apikey"
    echo "  - OpenAI: https://platform.openai.com/api-keys"
    echo "  - Anthropic: https://console.anthropic.com/"
    echo ""
    read -p "Press Enter after you've added your API key to backend/.env..."
fi

# Check if Prometheus clone exists
if [ ! -d "/home/user/prometheus-clone" ]; then
    echo -e "${YELLOW}⚠️  Prometheus engine not found${NC}"
    echo "This is optional - the platform will work without it."
fi

# Stop any existing containers
echo ""
echo "🛑 Stopping any existing containers..."
docker-compose -f docker-compose.fixitpro.yml down 2>/dev/null

# Start services
echo ""
echo "📦 Starting all services..."
echo "   - PostgreSQL (database)"
echo "   - Neo4j (knowledge graph)"
echo "   - Redis (job queue)"
echo "   - Backend API"
echo "   - Frontend"
echo ""

docker-compose -f docker-compose.fixitpro.yml up -d

if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Failed to start services${NC}"
    echo "Check the error messages above."
    exit 1
fi

# Wait for services to be ready
echo ""
echo "⏳ Waiting for services to be ready..."
sleep 15

# Check if backend is healthy
echo "🔍 Checking backend health..."
for i in {1..30}; do
    if curl -f http://localhost:8000/health > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Backend is ready!${NC}"
        break
    fi
    if [ $i -eq 30 ]; then
        echo -e "${RED}❌ Backend failed to start${NC}"
        echo ""
        echo "Check logs with:"
        echo "  docker-compose -f docker-compose.fixitpro.yml logs backend"
        exit 1
    fi
    sleep 2
    echo -n "."
done

# Run database migrations
echo ""
echo "🗄️  Running database migrations..."
docker-compose -f docker-compose.fixitpro.yml exec -T backend alembic upgrade head

if [ $? -ne 0 ]; then
    echo -e "${YELLOW}⚠️  Migrations may have already run or database not ready${NC}"
else
    echo -e "${GREEN}✅ Database migrations complete${NC}"
fi

# Check if frontend is ready
echo ""
echo "🔍 Checking frontend..."
sleep 5

if curl -f http://localhost:5173 > /dev/null 2>&1; then
    echo -e "${GREEN}✅ Frontend is ready!${NC}"
else
    echo -e "${YELLOW}⚠️  Frontend might still be starting...${NC}"
fi

# Success message
echo ""
echo "=============================================="
echo -e "${GREEN}✅ Vybekoderz Fix-It Pro is running!${NC}"
echo "=============================================="
echo ""
echo "🌐 Access Points:"
echo "   Frontend:    http://localhost:5173/fixitpro/auth"
echo "   Backend API: http://localhost:8000"
echo "   API Docs:    http://localhost:8000/docs"
echo "   Neo4j:       http://localhost:7474"
echo "                (user: neo4j, pass: changeme123)"
echo ""
echo "📝 Next Steps:"
echo "   1. Open http://localhost:5173/fixitpro/auth"
echo "   2. Register a new account"
echo "   3. Add a GitHub project"
echo "   4. Create your first AI-powered job!"
echo ""
echo "📊 View Logs:"
echo "   docker-compose -f docker-compose.fixitpro.yml logs -f"
echo ""
echo "🛑 Stop Services:"
echo "   docker-compose -f docker-compose.fixitpro.yml down"
echo ""
echo "=============================================="
