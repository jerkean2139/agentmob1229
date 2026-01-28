# Vybekoderz Fix-It Pro

**AI-Powered Automated Software Engineering Platform**

Vybekoderz Fix-It Pro is a micro-SaaS platform that leverages the Prometheus AI engine to automatically fix bugs, implement features, and analyze codebases. Built for teams who want to accelerate software development with AI assistance.

## Features

### Core Capabilities
- **Automated Bug Fixing** - AI analyzes bugs and generates validated patches
- **Feature Implementation** - Describe a feature and let AI implement it
- **Code Analysis** - Ask questions about your codebase in natural language
- **Multi-Agent AI** - Specialized AI agents work together to solve complex problems
- **Knowledge Graph** - Deep understanding of code structure using Neo4j
- **Docker Isolation** - Safe testing in containerized environments

### Platform Features
- **Team Management** - Collaborate with your team on projects
- **GitHub Integration** - Connect repositories and sync issues
- **Environment Configuration** - Manage database credentials and env vars securely
- **Job Tracking** - Monitor AI-driven tasks in real-time
- **Test Validation** - Automatic testing before applying changes

## Tech Stack

### Frontend
- **React 18** with TypeScript
- **Vite** for fast development
- **TailwindCSS** for styling
- **React Router** for navigation

### Backend
- **FastAPI** (Python 3.11+) - High-performance async API
- **SQLAlchemy** - ORM with async support
- **Alembic** - Database migrations
- **JWT Authentication** - Secure token-based auth

### Databases
- **PostgreSQL** - Primary data storage
- **Neo4j** - Knowledge graph for code understanding
- **Redis** - Job queue and caching

### AI Engine
- **Prometheus** - Multi-agent AI system
- **LangGraph** - Agent orchestration
- **OpenAI/Claude/Gemini** - LLM support

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 20+ (for local development)
- Python 3.11+ (for local development)
- GitHub account for repo integration

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd agentmob1229
```

### 2. Set Up Environment Variables

**Backend:**
```bash
cd backend
cp .env.example .env
# Edit .env with your API keys and settings
```

Required environment variables:
- `SECRET_KEY` - Generate a secure random key
- `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` - For AI models
- `DATABASE_URL` - PostgreSQL connection (auto-configured in Docker)

### 3. Start Services with Docker Compose

```bash
# Start all services (PostgreSQL, Neo4j, Redis, Backend, Frontend)
docker-compose -f docker-compose.fixitpro.yml up -d

# View logs
docker-compose -f docker-compose.fixitpro.yml logs -f
```

Services will be available at:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Neo4j Browser: http://localhost:7474
- PostgreSQL: localhost:5432

### 4. Run Database Migrations

```bash
# Enter backend container
docker-compose -f docker-compose.fixitpro.yml exec backend bash

# Run migrations
alembic upgrade head
```

### 5. Access the Application

1. Open http://localhost:5173/fixitpro/auth
2. Register a new account with your team name
3. You'll be redirected to the dashboard

## Usage Guide

### Adding a GitHub Project

1. Navigate to **Projects** page
2. Click **Add Project**
3. Enter:
   - **Project Name** (e.g., "My Web App")
   - **GitHub Repository** (format: `owner/repo`)
   - **GitHub Token** ([Create one here](https://github.com/settings/tokens))
     - Required scopes: `repo`, `read:org`
4. Click **Add Project**

### Configuring Environment

1. Go to project **Settings**
2. Add environment configurations:
   - **Environment Name** (e.g., "production", "staging")
   - **Database URL** (for running tests)
   - **Database Type** (postgres, mysql, mongodb, etc.)
   - **Environment Variables** (as JSON)

Example environment variables:
```json
{
  "NODE_ENV": "test",
  "API_KEY": "test-key",
  "DATABASE_URL": "postgresql://user:pass@localhost/testdb"
}
```

### Creating a Job

1. Open a project
2. Click **New Job**
3. Select job type:
   - **Fix Bug** - Provide bug description
   - **Implement Feature** - Describe the feature
   - **Answer Question** - Ask about the codebase
4. Optionally link to a GitHub issue
5. Provide detailed description
6. Click **Create Job**

The AI will:
1. Clone your repository
2. Analyze the codebase
3. Generate a solution
4. Run tests in a Docker container
5. Create a pull request (if successful)

### Monitoring Jobs

- **Pending** - Job is queued
- **Running** - AI is working on it
- **Completed** - Solution ready, PR created
- **Failed** - Error occurred, check logs

## Development

### Local Development (Without Docker)

**Backend:**
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up database (start PostgreSQL first)
alembic upgrade head

# Run development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Frontend:**
```bash
# Install dependencies
npm install

# Start development server
npm run dev
```

### Database Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

### API Documentation

Once the backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     Frontend (React)                     │
│  - Dashboard  - Projects  - Jobs  - Settings             │
└──────────────────────┬──────────────────────────────────┘
                       │
                       │ HTTP/REST
                       │
┌──────────────────────┴──────────────────────────────────┐
│                   Backend (FastAPI)                      │
│  - Auth  - Projects API  - Jobs API  - GitHub Service   │
└──────────┬────────────────────────────┬─────────────────┘
           │                            │
           │                            │
    ┌──────┴─────┐              ┌──────┴─────────┐
    │ PostgreSQL │              │  Prometheus AI  │
    │  (Data)    │              │  Multi-Agent    │
    └────────────┘              └────────┬────────┘
                                         │
                            ┌────────────┴──────────┐
                            │                       │
                       ┌────┴────┐           ┌──────┴──────┐
                       │  Neo4j  │           │   Docker    │
                       │ (Graph) │           │ (Isolation) │
                       └─────────┘           └─────────────┘
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user & team
- `POST /api/v1/auth/login` - Login user
- `GET /api/v1/auth/me` - Get current user

### Projects
- `GET /api/v1/projects` - List projects
- `POST /api/v1/projects` - Create project
- `GET /api/v1/projects/{id}` - Get project details
- `POST /api/v1/projects/{id}/environments` - Add environment
- `GET /api/v1/projects/{id}/jobs` - List jobs
- `POST /api/v1/projects/{id}/jobs` - Create job
- `GET /api/v1/projects/{id}/jobs/{job_id}` - Get job details

## Configuration

### Environment Variables (Backend)

| Variable | Description | Default |
|----------|-------------|---------|
| `APP_NAME` | Application name | Vybekoderz Fix-It Pro |
| `DEBUG` | Debug mode | False |
| `DATABASE_URL` | PostgreSQL connection | - |
| `SECRET_KEY` | JWT secret key | - |
| `GITHUB_CLIENT_ID` | GitHub OAuth client ID | - |
| `GITHUB_CLIENT_SECRET` | GitHub OAuth secret | - |
| `OPENAI_API_KEY` | OpenAI API key | - |
| `ANTHROPIC_API_KEY` | Anthropic (Claude) API key | - |
| `NEO4J_URI` | Neo4j connection | bolt://localhost:7687 |
| `NEO4J_PASSWORD` | Neo4j password | password |
| `REDIS_URL` | Redis connection | redis://localhost:6379 |
| `PROMETHEUS_PATH` | Path to Prometheus engine | /home/user/prometheus-clone |

## Security Considerations

1. **API Keys** - Store securely in environment variables
2. **GitHub Tokens** - Encrypt before storing in database
3. **Database Credentials** - Encrypt environment configurations
4. **JWT Secrets** - Use strong random keys in production
5. **Rate Limiting** - Implement rate limiting for API endpoints
6. **CORS** - Configure allowed origins properly

## Troubleshooting

### Backend won't start
- Check PostgreSQL is running: `docker-compose ps`
- Verify DATABASE_URL in .env
- Run migrations: `alembic upgrade head`

### Frontend can't connect to backend
- Ensure backend is running on port 8000
- Check CORS settings in `backend/app/main.py`
- Verify proxy settings in `vite.config.ts`

### Jobs failing
- Check AI API keys are set correctly
- Verify GitHub token has correct permissions
- Review logs: `docker-compose logs backend`

### Database errors
- Reset database: `docker-compose down -v && docker-compose up -d`
- Run migrations again: `alembic upgrade head`

## Contributing

This is a micro-SaaS platform built for team use. Contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

[Your License Here]

## Support

For issues and questions:
- GitHub Issues: [Create an issue](https://github.com/your-org/your-repo/issues)
- Documentation: See `/docs` folder
- Email: support@vybekoderz.com

---

Built with ❤️ by Vybekoderz Team
Powered by Prometheus AI Engine
