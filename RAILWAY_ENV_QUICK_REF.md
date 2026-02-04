# Railway Environment Variables - Quick Reference

## 🚀 Copy-Paste Ready

### Backend Service Variables

```bash
# === REQUIRED ===

# Database (Railway auto-provides, just convert format)
DATABASE_URL=postgresql+asyncpg://${{Postgres.USER}}:${{Postgres.PASSWORD}}@${{Postgres.HOST}}:${{Postgres.PORT}}/${{Postgres.DATABASE}}

# Security - Generate with: python backend/generate_secret_key.py
SECRET_KEY=PASTE_YOUR_GENERATED_KEY_HERE

# AI API Key - Get from OpenAI/Anthropic/Google (need at least ONE)
OPENAI_API_KEY=sk-...
# OR
ANTHROPIC_API_KEY=sk-ant-...
# OR
GEMINI_API_KEY=...

# Neo4j - Get from neo4j.com/cloud/aura (free tier available)
NEO4J_URI=neo4j+s://xxxxx.databases.neo4j.io
NEO4J_USER=neo4j
NEO4J_PASSWORD=your_neo4j_password

# Redis (Railway auto-provides)
REDIS_URL=${{Redis.REDIS_URL}}

# === OPTIONAL ===

# App Config
APP_NAME=Vybekoderz Fix-It Pro
DEBUG=False

# CORS - Add your frontend Railway URL after deployment
CORS_ORIGINS=https://your-frontend.railway.app,http://localhost:5173

# GitHub OAuth (optional)
GITHUB_CLIENT_ID=your_github_client_id
GITHUB_CLIENT_SECRET=your_github_client_secret
```

### Frontend Service Variables

```bash
# Backend API URL - Add your backend Railway URL
VITE_API_URL=https://your-backend.railway.app

# Build config
NODE_ENV=production
```

## 📋 Where to Get API Keys

### 1. Generate SECRET_KEY (Required)

**Run locally:**
```bash
cd backend
python generate_secret_key.py
```

**Or use OpenSSL:**
```bash
openssl rand -hex 32
```

**Or use Python one-liner:**
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 2. OpenAI API Key (Option 1)

1. Visit: https://platform.openai.com/api-keys
2. Sign up / Log in
3. Click **Create new secret key**
4. Copy the key (starts with `sk-`)
5. Paste as: `OPENAI_API_KEY=sk-...`

**Models available:** GPT-4, GPT-3.5-turbo, etc.

### 3. Anthropic API Key (Option 2)

1. Visit: https://console.anthropic.com/
2. Sign up / Log in
3. Go to **API Keys**
4. Copy your key (starts with `sk-ant-`)
5. Paste as: `ANTHROPIC_API_KEY=sk-ant-...`

**Models available:** Claude 3 Opus, Sonnet, Haiku

### 4. Neo4j Aura (Required)

1. Visit: https://neo4j.com/cloud/aura/
2. Sign up for **free tier** (no credit card required)
3. Click **Create Instance** → **Free**
4. Choose **Blank Instance**
5. Download credentials or save them:
   - Connection URI (e.g., `neo4j+s://xxxxx.databases.neo4j.io`)
   - Username (usually `neo4j`)
   - Password (save this!)
6. Add to Railway:
   ```
   NEO4J_URI=neo4j+s://xxxxx.databases.neo4j.io
   NEO4J_USER=neo4j
   NEO4J_PASSWORD=your_password
   ```

### 5. GitHub OAuth (Optional)

Only needed if you want "Login with GitHub" feature.

1. Visit: https://github.com/settings/developers
2. Click **New OAuth App**
3. Fill in:
   - App name: `Vybekoderz Fix-It Pro`
   - Homepage URL: `https://your-app.railway.app`
   - Authorization callback URL: `https://your-app.railway.app/api/v1/auth/github/callback`
4. Save **Client ID** and **Client Secret**
5. Add to Railway:
   ```
   GITHUB_CLIENT_ID=your_client_id
   GITHUB_CLIENT_SECRET=your_client_secret
   ```

## ⚡ Quick Setup Steps

### In Railway Dashboard:

1. **Create PostgreSQL database**
   - Railway auto-provides `DATABASE_URL`

2. **Create Redis database**
   - Railway auto-provides `REDIS_URL`

3. **Backend Service → Variables**
   ```
   Click "New Variable" for each:

   ✅ DATABASE_URL (use template above)
   ✅ SECRET_KEY (generate it first!)
   ✅ OPENAI_API_KEY or ANTHROPIC_API_KEY
   ✅ NEO4J_URI
   ✅ NEO4J_USER
   ✅ NEO4J_PASSWORD
   ✅ REDIS_URL (use Railway reference)
   ```

4. **Frontend Service → Variables**
   ```
   ✅ VITE_API_URL (your backend Railway URL)
   ```

5. **Deploy both services**

## 🔍 Verify Setup

After deployment, check:

### Backend Health
```bash
curl https://your-backend.railway.app/health
# Should return: {"status":"healthy"}
```

### Frontend Access
```
https://your-frontend.railway.app/fixitpro/auth
# Should show login/register page
```

### Database Migration
Check backend logs for:
```
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade -> 001
```

## ⚠️ Common Issues

### "SECRET_KEY must be set"
- Generate a key: `python backend/generate_secret_key.py`
- Add to Railway variables

### "Could not connect to database"
- Check `DATABASE_URL` format is `postgresql+asyncpg://...`
- Use Railway variable references: `${{Postgres.USER}}`

### "Neo4j connection failed"
- Verify Neo4j Aura instance is running
- Check URI format: `neo4j+s://...` (note the `+s`)
- Confirm username/password are correct

### Frontend shows "Network Error"
- Update `VITE_API_URL` with correct backend URL
- Check backend CORS allows frontend domain
- Add frontend URL to `CORS_ORIGINS` in backend

## 💡 Pro Tips

1. **Use Railway References** for database URLs:
   ```
   ${{Postgres.DATABASE_URL}}
   ${{Redis.REDIS_URL}}
   ```

2. **Copy .env.example** locally, fill it out, then copy values to Railway

3. **Test locally first** with Docker Compose before deploying to Railway

4. **Set DEBUG=False** in production for security

5. **Add CORS_ORIGINS** after frontend is deployed:
   ```
   CORS_ORIGINS=https://your-app.railway.app,https://www.your-app.com
   ```

6. **Keep secrets safe**:
   - Never commit `.env` to Git
   - Rotate API keys periodically
   - Use different keys for dev/staging/production

## 📊 Costs

**Free Tier Available:**
- Neo4j Aura: Free tier (200k nodes, 400k relationships)
- Railway: $5 credit/month on free plan
- OpenAI: Pay-as-you-go (no minimum)
- Anthropic: Pay-as-you-go (no minimum)

**Estimated Monthly:**
- Railway: $5-20 (depending on usage)
- AI APIs: $5-50 (varies with usage)
- Neo4j: $0 (free tier) or $65+ (paid)

---

**Need help?** Check full guide: [RAILWAY_DEPLOYMENT.md](./RAILWAY_DEPLOYMENT.md)
