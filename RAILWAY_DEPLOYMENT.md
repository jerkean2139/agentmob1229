# Railway Deployment Guide - Vybekoderz Fix-It Pro

This guide will help you deploy Vybekoderz Fix-It Pro to Railway with all required services.

## Architecture Overview

Your Railway project will have these services:
1. **Backend** - FastAPI Python application
2. **Frontend** - React + Vite application
3. **PostgreSQL** - Database (Railway managed)
4. **Redis** - Job queue (Railway managed)
5. **Neo4j** - Knowledge graph (external - see Neo4j Aura)

## Step-by-Step Deployment

### 1. Create a New Railway Project

1. Go to [Railway](https://railway.app)
2. Click **New Project**
3. Select **Deploy from GitHub repo**
4. Choose your repository: `jerkean2139/agentmob1229`
5. Select the branch: `claude/github-saas-integration-GjmmV`

### 2. Add PostgreSQL Database

1. In your Railway project, click **New**
2. Select **Database** → **PostgreSQL**
3. Railway will automatically create a PostgreSQL instance
4. Note: The `DATABASE_URL` will be automatically available to your services

### 3. Add Redis

1. Click **New** again
2. Select **Database** → **Redis**
3. Railway will create a Redis instance
4. Note: The `REDIS_URL` will be automatically available

### 4. Set Up Neo4j (External)

Railway doesn't offer Neo4j, so use Neo4j Aura (free tier available):

1. Go to [Neo4j Aura](https://neo4j.com/cloud/aura/)
2. Create a free instance
3. Save the credentials (URI, username, password)
4. You'll add these as environment variables

### 5. Deploy Backend Service

1. In Railway project, click **New** → **Empty Service**
2. Name it: `backend`
3. Click **Settings** → **Source**
4. Set **Root Directory**: `backend`
5. Click **Variables** tab and add these environment variables:

#### Backend Environment Variables

**Required:**
```
APP_NAME=Vybekoderz Fix-It Pro
APP_VERSION=1.0.0
DEBUG=False

# Database (automatically set by Railway)
DATABASE_URL=${{Postgres.DATABASE_URL}}

# Convert to async format
DATABASE_URL=postgresql+asyncpg://user:pass@host:port/dbname

# Security - GENERATE A SECURE KEY!
SECRET_KEY=<generate-with-openssl-rand-hex-32>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# AI Model API (add at least ONE)
OPENAI_API_KEY=sk-...
# OR
ANTHROPIC_API_KEY=sk-ant-...
# OR
GEMINI_API_KEY=...

# Neo4j (from Neo4j Aura)
NEO4J_URI=neo4j+s://xxxxx.databases.neo4j.io
NEO4J_USER=neo4j
NEO4J_PASSWORD=<your-neo4j-password>

# Redis (automatically set by Railway)
REDIS_URL=${{Redis.REDIS_URL}}

# Prometheus Path (not needed in Railway, optional)
PROMETHEUS_PATH=/app/prometheus
```

**Optional:**
```
# GitHub OAuth (for GitHub login)
GITHUB_CLIENT_ID=...
GITHUB_CLIENT_SECRET=...
```

6. In **Settings** → **Deploy**, verify:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port $PORT`

7. Click **Deploy**

### 6. Deploy Frontend Service

1. Click **New** → **Empty Service**
2. Name it: `frontend`
3. Click **Settings** → **Source**
4. Set **Root Directory**: `/` (root of repo)
5. Click **Variables** tab and add:

#### Frontend Environment Variables

```
# Backend API URL - use your Railway backend URL
VITE_API_URL=https://<your-backend-service>.railway.app

# Node environment
NODE_ENV=production
```

6. In **Settings** → **Deploy**, set:
   - **Build Command**: `npm install && npm run build`
   - **Start Command**: `npm run preview -- --host 0.0.0.0 --port $PORT`

7. Click **Deploy**

### 7. Configure Database URL Format

Railway's PostgreSQL URL is in format: `postgresql://...`
But our backend needs: `postgresql+asyncpg://...`

**Option A: Use Railway's reference (recommended)**
1. In backend service variables, click **Raw Editor**
2. Add this variable:
```
DATABASE_URL=postgresql+asyncpg://${{Postgres.USER}}:${{Postgres.PASSWORD}}@${{Postgres.HOST}}:${{Postgres.PORT}}/${{Postgres.DATABASE}}
```

**Option B: Manual copy and modify**
1. Copy the `DATABASE_URL` from PostgreSQL service
2. Change `postgresql://` to `postgresql+asyncpg://`
3. Paste into backend service variables

### 8. Generate Secure SECRET_KEY

Run this command locally to generate a secure key:

```bash
openssl rand -hex 32
```

Or in Python:
```python
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Add this as the `SECRET_KEY` environment variable.

### 9. Configure CORS

After frontend deploys, update backend environment variables:

1. Get your frontend Railway URL: `https://your-frontend.railway.app`
2. Add to backend variables:
```
CORS_ORIGINS=https://your-frontend.railway.app
```

3. Update backend code to use it (already configured to allow localhost + production)

### 10. Set Up Custom Domains (Optional)

1. In each service, go to **Settings** → **Domains**
2. Click **Generate Domain** or **Custom Domain**
3. For custom domains:
   - Backend: `api.yourapp.com`
   - Frontend: `app.yourapp.com` or `yourapp.com`

## Environment Variables Summary

### Backend Service

| Variable | Description | Example | Required |
|----------|-------------|---------|----------|
| `DATABASE_URL` | PostgreSQL connection | `postgresql+asyncpg://...` | ✅ Yes |
| `SECRET_KEY` | JWT signing key | `<random-32-byte-hex>` | ✅ Yes |
| `OPENAI_API_KEY` | OpenAI API key | `sk-...` | ⚠️ One AI key required |
| `ANTHROPIC_API_KEY` | Anthropic/Claude key | `sk-ant-...` | ⚠️ One AI key required |
| `GEMINI_API_KEY` | Google Gemini key | `...` | ⚠️ One AI key required |
| `NEO4J_URI` | Neo4j connection | `neo4j+s://xxx.neo4j.io` | ✅ Yes |
| `NEO4J_USER` | Neo4j username | `neo4j` | ✅ Yes |
| `NEO4J_PASSWORD` | Neo4j password | `...` | ✅ Yes |
| `REDIS_URL` | Redis connection | `redis://...` | ✅ Yes (auto) |
| `DEBUG` | Debug mode | `False` | No |
| `ALGORITHM` | JWT algorithm | `HS256` | No (default) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiry | `30` | No (default) |
| `GITHUB_CLIENT_ID` | GitHub OAuth ID | `...` | No |
| `GITHUB_CLIENT_SECRET` | GitHub OAuth secret | `...` | No |

### Frontend Service

| Variable | Description | Example | Required |
|----------|-------------|---------|----------|
| `VITE_API_URL` | Backend API URL | `https://backend.railway.app` | ✅ Yes |
| `NODE_ENV` | Environment | `production` | No |

## Getting API Keys

### OpenAI API Key
1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Create new secret key
3. Copy and save (you won't see it again)
4. Add to Railway as `OPENAI_API_KEY`

### Anthropic (Claude) API Key
1. Go to [Anthropic Console](https://console.anthropic.com/)
2. Get API key from dashboard
3. Add to Railway as `ANTHROPIC_API_KEY`

### Neo4j Aura
1. Go to [Neo4j Aura](https://console.neo4j.io/)
2. Create free instance
3. Save connection URI, username, and password
4. Add to Railway as `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`

## Post-Deployment Steps

### 1. Run Database Migrations

After backend deploys successfully:

1. In Railway, go to backend service
2. Click **Deployments** tab
3. Find the latest deployment
4. Click **View Logs**
5. Verify you see: `alembic upgrade head` succeeded

If migrations didn't run, manually trigger:
1. Go to backend service **Settings** → **Deploy**
2. Click **Restart**

### 2. Test the Application

1. Open your frontend URL: `https://your-frontend.railway.app/fixitpro/auth`
2. Register a new account
3. Add a test project with a GitHub repo
4. Create a simple job to verify everything works

### 3. Set Up Monitoring

Railway provides:
- **Metrics** - CPU, Memory, Network usage
- **Logs** - Real-time application logs
- **Alerts** - Set up notifications for failures

Access these in each service's dashboard.

## Troubleshooting

### Backend Won't Start

**Check logs for:**
- Database connection errors → Verify `DATABASE_URL` format
- Missing environment variables → Add required vars
- Migration errors → Check PostgreSQL is running

**Solution:**
```bash
# Verify DATABASE_URL format
postgresql+asyncpg://USER:PASSWORD@HOST:PORT/DATABASE
```

### Frontend Can't Connect to Backend

**Check:**
- `VITE_API_URL` points to backend Railway URL
- Backend CORS allows frontend domain
- Backend service is running (check status)

**Solution:**
Update backend code or add CORS_ORIGINS variable.

### Database Connection Errors

**Error:** `Could not connect to PostgreSQL`

**Solution:**
1. Use Railway's variable references: `${{Postgres.DATABASE_URL}}`
2. Ensure format is `postgresql+asyncpg://...`
3. Check PostgreSQL service is running

### Neo4j Connection Fails

**Error:** `Failed to connect to Neo4j`

**Solution:**
1. Verify Neo4j Aura instance is running
2. Check URI format: `neo4j+s://xxx.databases.neo4j.io`
3. Confirm username/password are correct
4. Ensure firewall allows Railway's IP addresses

### Migrations Not Running

**Solution:**
1. Check start command includes: `alembic upgrade head`
2. Manually run in Railway console (if available)
3. Check logs for specific migration errors

## Scaling & Production

### Enable Auto-scaling

1. Go to service **Settings** → **Deploy**
2. Increase **Replicas** for high availability
3. Set **Auto-restart** policies

### Add Health Checks

Backend already has `/health` endpoint.

Railway will automatically:
- Monitor service health
- Restart if unhealthy
- Route traffic to healthy instances

### Set Resource Limits

1. In service settings, configure:
   - Memory limits
   - CPU allocation
   - Disk space

### Enable Logging & Monitoring

1. Set up log retention in Railway
2. Consider external monitoring (Sentry, Datadog)
3. Set up alerts for errors

## Cost Estimation

**Railway Pricing (as of 2024):**
- **Starter Plan**: $5/month + usage
- **PostgreSQL**: Included
- **Redis**: Included
- **Compute**: ~$0.000231/GB-hour

**External Services:**
- **Neo4j Aura Free**: $0 (limited)
- **OpenAI API**: Pay per token
- **Anthropic API**: Pay per token

**Estimated Monthly Cost:**
- Railway: $10-20/month (light usage)
- AI APIs: Variable (depends on usage)
- Neo4j: Free tier adequate for testing

## Security Checklist

- [ ] Generate strong `SECRET_KEY` (32+ bytes)
- [ ] Set `DEBUG=False` in production
- [ ] Use environment variables for all secrets
- [ ] Enable HTTPS (Railway does this automatically)
- [ ] Rotate API keys regularly
- [ ] Set up backup strategy for PostgreSQL
- [ ] Configure CORS properly
- [ ] Use GitHub tokens with minimal permissions
- [ ] Encrypt sensitive data in database
- [ ] Set up rate limiting (optional)

## Support

If you encounter issues:
1. Check Railway logs first
2. Verify all environment variables
3. Test each service independently
4. Review this guide's troubleshooting section
5. Check Railway's [documentation](https://docs.railway.app)

---

**Next Steps After Deployment:**
1. Test all features (auth, projects, jobs)
2. Set up custom domains
3. Configure GitHub OAuth (optional)
4. Add monitoring and alerts
5. Create your first AI-powered bug fix!

🚀 Your Vybekoderz Fix-It Pro is now live on Railway!
