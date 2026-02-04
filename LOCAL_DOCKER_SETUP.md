# 🚀 Local Docker Desktop Setup - Vybekoderz Fix-It Pro

## Prerequisites
✅ Docker Desktop installed and running
✅ Git installed
✅ At least one AI API key (OpenAI or Anthropic)

## Quick Start (5 Minutes)

### Step 1: Clone the Repository

Open your terminal and run:

```bash
# Clone your repository
git clone https://github.com/jerkean2139/agentmob1229.git
cd agentmob1229

# Switch to the Fix-It Pro branch
git checkout claude/github-saas-integration-GjmmV
```

### Step 2: Configure Environment Variables

```bash
# Navigate to backend and copy env file
cd backend
cp .env.example .env

# Edit .env with your favorite editor
# On Mac/Linux:
nano .env
# On Windows:
notepad .env
```

**Required: Add at least ONE AI API key:**

```bash
# Option 1: OpenAI (Get from https://platform.openai.com/api-keys)
OPENAI_API_KEY=sk-your-actual-key-here

# Option 2: Anthropic/Claude (Get from https://console.anthropic.com/)
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here

# Option 3: Google Gemini
GEMINI_API_KEY=your-key-here
```

**Optional: Generate a secure SECRET_KEY**

```bash
# Run in backend directory
python generate_secret_key.py

# Copy the output and replace SECRET_KEY in .env
```

Save and close the file.

### Step 3: Start All Services

```bash
# Go back to project root
cd ..

# Start everything with Docker Compose
docker-compose -f docker-compose.fixitpro.yml up -d

# This will start:
# - PostgreSQL (port 5432)
# - Neo4j (ports 7474, 7687)
# - Redis (port 6379)
# - Backend API (port 8000)
# - Frontend (port 5173)
```

### Step 4: Run Database Migrations

Wait about 30 seconds for services to start, then:

```bash
# Run migrations
docker-compose -f docker-compose.fixitpro.yml exec backend alembic upgrade head
```

You should see:
```
INFO  [alembic.runtime.migration] Running upgrade -> 001, initial schema
```

### Step 5: Access the Application

Open your browser to:

**Frontend:** http://localhost:5173/fixitpro/auth

You should see the login/register page!

## 📊 Verify Services Are Running

Check all containers are up:

```bash
docker-compose -f docker-compose.fixitpro.yml ps
```

You should see all services as "Up":
- fixitpro-postgres
- fixitpro-neo4j
- fixitpro-redis
- fixitpro-backend
- fixitpro-frontend

## 🔍 View Logs

**All services:**
```bash
docker-compose -f docker-compose.fixitpro.yml logs -f
```

**Just backend:**
```bash
docker-compose -f docker-compose.fixitpro.yml logs -f backend
```

**Just frontend:**
```bash
docker-compose -f docker-compose.fixitpro.yml logs -f frontend
```

Press `Ctrl+C` to stop viewing logs.

## 🧪 Test the Application

### 1. Test Backend API

```bash
curl http://localhost:8000/health
```

Should return: `{"status":"healthy"}`

### 2. Test Frontend

Visit: http://localhost:5173/fixitpro/auth

### 3. Create an Account

1. Click **Register** tab
2. Fill in:
   - Full Name: Your Name
   - Team Name: Your Team
   - Email: your@email.com
   - Password: (at least 8 characters)
3. Click **Create Account**

### 4. Add Your First Project

1. After login, you'll see the dashboard
2. Click **Add Project**
3. Fill in:
   - Project Name: "Test Project"
   - GitHub Repository: "yourusername/yourrepo"
   - GitHub Token: [Generate one here](https://github.com/settings/tokens)
     - Click "Generate new token (classic)"
     - Select scopes: `repo` (full control)
     - Copy the token
4. Click **Add Project**

### 5. Create a Test Job

1. Click on your project
2. Click **New Job**
3. Select: **Fix Bug**
4. Fill in:
   - Title: "Test bug fix"
   - Description: "Fix the login validation issue"
5. Click **Create Job**

## 🛠️ Common Commands

### Stop all services
```bash
docker-compose -f docker-compose.fixitpro.yml down
```

### Stop and remove volumes (fresh start)
```bash
docker-compose -f docker-compose.fixitpro.yml down -v
```

### Restart a specific service
```bash
docker-compose -f docker-compose.fixitpro.yml restart backend
```

### View backend shell
```bash
docker-compose -f docker-compose.fixitpro.yml exec backend bash
```

### View database
```bash
docker-compose -f docker-compose.fixitpro.yml exec postgres psql -U vybekoderz
```

## 🌐 Access Points

| Service | URL | Credentials |
|---------|-----|-------------|
| Frontend | http://localhost:5173/fixitpro/auth | Register new account |
| Backend API | http://localhost:8000 | N/A |
| API Docs | http://localhost:8000/docs | N/A |
| Neo4j Browser | http://localhost:7474 | user: `neo4j`, pass: `changeme123` |
| PostgreSQL | localhost:5432 | user: `vybekoderz`, pass: `changeme123`, db: `vybekoderz` |
| Redis | localhost:6379 | No auth |

## ❌ Troubleshooting

### Port Already in Use

If you get "port is already allocated":

```bash
# Check what's using the port (example for port 5432)
# On Mac/Linux:
lsof -i :5432

# On Windows:
netstat -ano | findstr :5432

# Stop the conflicting service or change ports in docker-compose.fixitpro.yml
```

### Backend Won't Start

Check logs:
```bash
docker-compose -f docker-compose.fixitpro.yml logs backend
```

Common issues:
- Missing AI API key → Add to `.env`
- Database not ready → Wait 30 seconds and try again
- Migration failed → Check PostgreSQL is running

### Frontend Shows "Network Error"

1. Check backend is running:
   ```bash
   curl http://localhost:8000/health
   ```

2. Check backend logs for errors:
   ```bash
   docker-compose -f docker-compose.fixitpro.yml logs backend
   ```

### Database Connection Error

```bash
# Restart PostgreSQL
docker-compose -f docker-compose.fixitpro.yml restart postgres

# Wait 10 seconds, then restart backend
docker-compose -f docker-compose.fixitpro.yml restart backend
```

### "No AI API Key" Error

You need at least one AI API key in `backend/.env`:

```bash
# Edit the file
cd backend
nano .env  # or use your preferred editor

# Add one of these:
OPENAI_API_KEY=sk-...
# OR
ANTHROPIC_API_KEY=sk-ant-...

# Restart backend
cd ..
docker-compose -f docker-compose.fixitpro.yml restart backend
```

## 🔄 Fresh Start

If things get messy, start fresh:

```bash
# Stop everything and remove volumes
docker-compose -f docker-compose.fixitpro.yml down -v

# Start again
docker-compose -f docker-compose.fixitpro.yml up -d

# Run migrations
docker-compose -f docker-compose.fixitpro.yml exec backend alembic upgrade head
```

## 📝 Development Workflow

### Make Code Changes

**Frontend changes:**
- Edit files in `src/pages/FixItPro/`
- Vite will auto-reload (hot reload enabled)
- Refresh browser to see changes

**Backend changes:**
- Edit files in `backend/app/`
- Backend will auto-reload (uvicorn --reload)
- API changes take effect immediately

### Add Database Changes

```bash
# Create a migration
docker-compose -f docker-compose.fixitpro.yml exec backend alembic revision --autogenerate -m "description"

# Apply migration
docker-compose -f docker-compose.fixitpro.yml exec backend alembic upgrade head
```

## 🎉 Success Checklist

- [ ] All 5 containers running (check with `docker-compose ps`)
- [ ] Backend health check returns `{"status":"healthy"}`
- [ ] Frontend loads at http://localhost:5173/fixitpro/auth
- [ ] Can register a new account
- [ ] Can create a project
- [ ] Can create a job
- [ ] Neo4j browser accessible at http://localhost:7474

## 🚀 Next Steps

1. **Get API Keys:**
   - [OpenAI API Key](https://platform.openai.com/api-keys)
   - [Anthropic API Key](https://console.anthropic.com/)

2. **Connect GitHub Repo:**
   - [Create GitHub Token](https://github.com/settings/tokens)
   - Use it when adding projects

3. **Test AI Features:**
   - Create a real project from your GitHub
   - Add environment with database credentials
   - Create a bug fix job
   - Watch the AI work!

---

**Need Help?**
- Check logs: `docker-compose -f docker-compose.fixitpro.yml logs -f`
- Restart services: `docker-compose -f docker-compose.fixitpro.yml restart`
- Fresh start: `docker-compose -f docker-compose.fixitpro.yml down -v && docker-compose -f docker-compose.fixitpro.yml up -d`
