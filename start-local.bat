@echo off
echo ================================
echo Starting Vybekoderz Fix-It Pro
echo ================================
echo.

REM Check if Docker is running
docker info >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker is not running!
    echo Please start Docker Desktop and try again.
    pause
    exit /b 1
)

echo [OK] Docker is running
echo.

REM Check if .env exists
if not exist "backend\.env" (
    echo WARNING: Creating backend\.env from example...
    copy backend\.env.example backend\.env
    echo.
    echo IMPORTANT: You need to add an AI API key!
    echo.
    echo Edit backend\.env and add ONE of these:
    echo   - GEMINI_API_KEY=... (Recommended - Free tier!)
    echo   - OPENAI_API_KEY=sk-...
    echo   - ANTHROPIC_API_KEY=sk-ant-...
    echo.
    echo Get your API key from:
    echo   - Gemini (Recommended): https://aistudio.google.com/app/apikey
    echo   - OpenAI: https://platform.openai.com/api-keys
    echo   - Anthropic: https://console.anthropic.com/
    echo.
    pause
)

REM Stop any existing containers
echo Stopping any existing containers...
docker-compose -f docker-compose.fixitpro.yml down 2>nul
echo.

REM Start services
echo Starting all services...
echo   - PostgreSQL (database)
echo   - Neo4j (knowledge graph)
echo   - Redis (job queue)
echo   - Backend API
echo   - Frontend
echo.

docker-compose -f docker-compose.fixitpro.yml up -d

if errorlevel 1 (
    echo ERROR: Failed to start services
    echo Check the error messages above.
    pause
    exit /b 1
)

REM Wait for services
echo.
echo Waiting for services to start...
timeout /t 15 /nobreak >nul

REM Run migrations
echo.
echo Running database migrations...
docker-compose -f docker-compose.fixitpro.yml exec -T backend alembic upgrade head

echo.
echo ================================
echo SUCCESS! Vybekoderz Fix-It Pro is running!
echo ================================
echo.
echo Access Points:
echo   Frontend:    http://localhost:5173/fixitpro/auth
echo   Backend API: http://localhost:8000
echo   API Docs:    http://localhost:8000/docs
echo   Neo4j:       http://localhost:7474
echo                (user: neo4j, pass: changeme123)
echo.
echo Next Steps:
echo   1. Open http://localhost:5173/fixitpro/auth
echo   2. Register a new account
echo   3. Add a GitHub project
echo   4. Create your first AI job!
echo.
echo View Logs:
echo   docker-compose -f docker-compose.fixitpro.yml logs -f
echo.
echo Stop Services:
echo   docker-compose -f docker-compose.fixitpro.yml down
echo.
echo ================================
pause
