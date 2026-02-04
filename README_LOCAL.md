# 🚀 Run Vybekoderz Fix-It Pro Locally with Docker

## Super Quick Start (3 Steps)

### 1. Get an AI API Key (Required)

You need **at least ONE** of these:

**Option A: Google Gemini (Recommended - Free tier available!)**
1. Go to https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy your key
4. **Why Gemini?** Free tier, fast, cost-effective, powerful

**Option B: OpenAI**
1. Go to https://platform.openai.com/api-keys
2. Create new secret key
3. Copy it (starts with `sk-`)

**Option C: Anthropic/Claude**
1. Go to https://console.anthropic.com/
2. Get your API key
3. Copy it (starts with `sk-ant-`)

### 2. Configure Your API Key

```bash
# On Mac/Linux:
cd backend
cp .env.example .env
nano .env  # or use any text editor

# On Windows:
cd backend
copy .env.example .env
notepad .env
```

Find these lines and add your key:
```bash
# Recommended: Add your Gemini API key
GEMINI_API_KEY=your-actual-key-here

# Or use one of these alternatives:
# OPENAI_API_KEY=sk-your-actual-key-here
# ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
```

Save and close.

### 3. Start Everything

**On Mac/Linux:**
```bash
./start-local.sh
```

**On Windows:**
```
start-local.bat
```

That's it! The script will:
- Start all Docker containers
- Run database migrations
- Check everything is working
- Show you the URLs

## Access the Application

**Frontend:** http://localhost:5173/fixitpro/auth

**Backend API:** http://localhost:8000

**API Docs:** http://localhost:8000/docs

## What's Running?

The Docker Compose will start:
- ✅ PostgreSQL (port 5432) - Main database
- ✅ Neo4j (ports 7474, 7687) - Knowledge graph
- ✅ Redis (port 6379) - Job queue
- ✅ Backend API (port 8000) - FastAPI Python server
- ✅ Frontend (port 5173) - React application

## First Time Setup

1. **Open** http://localhost:5173/fixitpro/auth
2. **Click** the "Register" tab
3. **Fill in:**
   - Full Name: Your Name
   - Team Name: Your Company/Team
   - Email: your@email.com
   - Password: (at least 8 characters)
4. **Click** "Create Account"
5. **You're in!** 🎉

## Add Your First Project

1. **Click** "Add Project" button
2. **Fill in:**
   - Project Name: "My App"
   - GitHub Repo: `username/repository`
   - GitHub Token: [Get one here](https://github.com/settings/tokens/new)
     - Select scope: `repo` (full control of private repositories)
     - Generate and copy the token
3. **Click** "Add Project"

## Create an AI Job

1. **Open** your project
2. **Click** "New Job"
3. **Select** job type:
   - Fix Bug
   - Implement Feature
   - Answer Question
4. **Describe** the issue or feature
5. **Click** "Create Job"
6. **Watch** the AI work its magic! ✨

## Useful Commands

### View Logs
```bash
docker-compose -f docker-compose.fixitpro.yml logs -f
```

### Stop Everything
```bash
docker-compose -f docker-compose.fixitpro.yml down
```

### Restart Services
```bash
docker-compose -f docker-compose.fixitpro.yml restart
```

### Fresh Start (Delete All Data)
```bash
docker-compose -f docker-compose.fixitpro.yml down -v
./start-local.sh  # or start-local.bat on Windows
```

### Check What's Running
```bash
docker-compose -f docker-compose.fixitpro.yml ps
```

## Troubleshooting

### "Port already in use"
Another app is using one of these ports: 5432, 7474, 7687, 6379, 8000, or 5173.

**Solution:**
```bash
# Find what's using the port (example: 8000)
# Mac/Linux:
lsof -i :8000

# Windows:
netstat -ano | findstr :8000

# Stop that application or change the port in docker-compose.fixitpro.yml
```

### Backend shows "No AI API key configured"
**Solution:**
1. Edit `backend/.env`
2. Add your Gemini API key: `GEMINI_API_KEY=your-key-here`
3. Get key from: https://aistudio.google.com/app/apikey
4. Restart: `docker-compose -f docker-compose.fixitpro.yml restart backend`

### Frontend shows "Network Error"
**Solution:**
```bash
# Check if backend is running
curl http://localhost:8000/health

# If not, check backend logs
docker-compose -f docker-compose.fixitpro.yml logs backend
```

### Database Migration Errors
**Solution:**
```bash
# Run migrations manually
docker-compose -f docker-compose.fixitpro.yml exec backend alembic upgrade head
```

### Everything is Broken
**Nuclear option - fresh start:**
```bash
# Stop everything and delete all data
docker-compose -f docker-compose.fixitpro.yml down -v

# Remove all images (optional)
docker-compose -f docker-compose.fixitpro.yml down --rmi all

# Start fresh
./start-local.sh  # or start-local.bat
```

## Project Structure

```
agentmob1229/
├── backend/              # Python FastAPI backend
│   ├── app/             # Application code
│   ├── alembic/         # Database migrations
│   ├── .env             # YOUR API KEYS (don't commit!)
│   └── requirements.txt # Python dependencies
├── src/
│   └── pages/FixItPro/  # React frontend pages
├── docker-compose.fixitpro.yml  # Docker services config
├── start-local.sh       # Mac/Linux startup script
└── start-local.bat      # Windows startup script
```

## Configuration Files

### `backend/.env` - Your API Keys
```bash
# Required: At least ONE AI API key (Gemini recommended)
GEMINI_API_KEY=your-key-here  # Get from: https://aistudio.google.com/app/apikey

# Alternative providers:
# OPENAI_API_KEY=sk-...
# ANTHROPIC_API_KEY=sk-ant-...

# Auto-configured by Docker Compose:
DATABASE_URL=postgresql+asyncpg://vybekoderz:changeme123@localhost:5432/vybekoderz
NEO4J_URI=bolt://localhost:7687
REDIS_URL=redis://localhost:6379
```

### `docker-compose.fixitpro.yml` - Service Configuration
Defines all 5 services and their ports. Edit this if you need to change ports.

## Development Mode

All services run with auto-reload:

**Frontend:**
- Edit `src/pages/FixItPro/*.tsx`
- Browser auto-refreshes

**Backend:**
- Edit `backend/app/**/*.py`
- Server auto-reloads

**Database:**
```bash
# Create migration
docker-compose -f docker-compose.fixitpro.yml exec backend alembic revision --autogenerate -m "add_field"

# Apply migration
docker-compose -f docker-compose.fixitpro.yml exec backend alembic upgrade head
```

## Security Notes

⚠️ **Never commit `backend/.env` to Git!** It contains your API keys.

The `.gitignore` already excludes it, but double-check:
```bash
cat .gitignore | grep .env
```

## Need Help?

1. **Check logs first:**
   ```bash
   docker-compose -f docker-compose.fixitpro.yml logs -f
   ```

2. **Restart specific service:**
   ```bash
   docker-compose -f docker-compose.fixitpro.yml restart backend
   ```

3. **Full restart:**
   ```bash
   docker-compose -f docker-compose.fixitpro.yml down
   ./start-local.sh
   ```

4. **Read full docs:**
   - `LOCAL_DOCKER_SETUP.md` - Detailed guide
   - `RAILWAY_DEPLOYMENT.md` - Deploy to production
   - `README.fixitpro.md` - Complete documentation

## Cost & Resources

**Free/Local:**
- Docker Desktop: Free
- All containers: Run on your machine
- Storage: ~2GB disk space

**Paid (when you use it):**
- OpenAI API: ~$0.002 per request (varies)
- Anthropic API: ~$0.003 per request (varies)
- No charges when idle

## What's Next?

1. ✅ Start the services (`./start-local.sh`)
2. ✅ Register an account
3. ✅ Add a GitHub project
4. ✅ Create a test job
5. 🚀 Deploy to Railway (see `RAILWAY_DEPLOYMENT.md`)

---

**Enjoying Vybekoderz Fix-It Pro?**

⭐ Star the repo if you find it useful!
🐛 Found a bug? Create an issue
💡 Have ideas? We'd love to hear them

Happy coding with AI! 🤖✨
