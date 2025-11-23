# Gate Compass Production Deployment Instructions

## Quick Local Deployment

1. **Run the deployment script**
   ```bash
   chmod +x deploy.sh
   ./deploy.sh
   ```

2. **Access the platform**
   - Frontend: http://localhost:3000
   - Backend: http://localhost:8000

---

## Docker (Recommended for Cloud)

1. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

2. **Edit `docker-compose.yml` for custom ports, volumes, or environment variables.**

---

## For full cloud, VPS, and platform-specific deployment, see the detailed guides below.

# Deployment Guide

This guide covers deploying GATE Compass to production environments.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Backend Deployment](#backend-deployment)
3. [Frontend Deployment](#frontend-deployment)
4. [Database Setup](#database-setup)
5. [Environment Configuration](#environment-configuration)
6. [Platform-Specific Guides](#platform-specific-guides)

## Prerequisites

### Required Services

- **Python 3.9+** runtime
- **Node.js 18+** runtime
- **PostgreSQL 14+** database (for production)
- **OpenAI API Key** (for chatbot functionality)

### Recommended Services

- **Redis** (for caching and session management)
- **Nginx** (as reverse proxy)
- **SSL Certificate** (Let's Encrypt recommended)
- **CDN** (Cloudflare, AWS CloudFront, etc.)

## Backend Deployment

### Option 1: Railway

Railway provides easy deployment with automatic HTTPS.

**Steps**:

1. **Install Railway CLI**:
```bash
npm install -g @railway/cli
```

2. **Login to Railway**:
```bash
railway login
```

3. **Initialize Project**:
```bash
cd backend
railway init
```

4. **Add PostgreSQL**:
```bash
railway add postgresql
```

5. **Set Environment Variables**:
```bash
railway variables set OPENAI_API_KEY=your_api_key_here
railway variables set CORS_ORIGINS=https://your-frontend-domain.com
```

6. **Deploy**:
```bash
railway up
```

7. **Initialize Database**:
```bash
railway run python init_db.py
```

### Option 2: Render

**Steps**:

1. Create new **Web Service** on [Render](https://render.com)

2. Connect your GitHub repository

3. Configure **Build Command**:
```bash
cd backend && pip install -r requirements.txt
```

4. Configure **Start Command**:
```bash
cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT
```

5. Add **Environment Variables**:
   - `DATABASE_URL`: (from Render PostgreSQL)
   - `OPENAI_API_KEY`: Your API key
   - `CORS_ORIGINS`: Your frontend URL
   - `DEBUG`: false
   - `LOG_LEVEL`: warning

6. Add **PostgreSQL Database** (from Render dashboard)

7. Run database initialization via Render Shell:
```bash
python init_db.py
```

### Option 3: Heroku

**Steps**:

1. **Install Heroku CLI**:
```bash
brew install heroku/brew/heroku  # macOS
# OR
curl https://cli-assets.heroku.com/install.sh | sh  # Linux
```

2. **Login**:
```bash
heroku login
```

3. **Create App**:
```bash
heroku create gate-compass-api
```

4. **Add PostgreSQL**:
```bash
heroku addons:create heroku-postgresql:mini
```

5. **Create Procfile** in backend directory:
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

6. **Set Environment Variables**:
```bash
heroku config:set OPENAI_API_KEY=your_api_key
heroku config:set CORS_ORIGINS=https://your-frontend.com
heroku config:set DEBUG=false
```

7. **Deploy**:
```bash
git subtree push --prefix backend heroku main
```

8. **Initialize Database**:
```bash
heroku run python init_db.py
```

### Option 4: VPS (DigitalOcean, AWS EC2, Linode)

**Steps**:

1. **SSH into server**:
```bash
ssh root@your-server-ip
```

2. **Install dependencies**:
```bash
# Update system
apt update && apt upgrade -y

# Install Python
apt install python3.9 python3-pip python3-venv -y

# Install PostgreSQL
apt install postgresql postgresql-contrib -y

# Install Nginx
apt install nginx -y
```

3. **Set up PostgreSQL**:
```bash
sudo -u postgres psql

CREATE DATABASE gate_compass;
CREATE USER gate_user WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE gate_compass TO gate_user;
\q
```

4. **Clone and setup project**:
```bash
cd /var/www
git clone https://github.com/yourusername/gate-compass.git
cd gate-compass/backend

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

5. **Create .env file**:
```bash
cat > .env << EOF
DATABASE_URL=postgresql://gate_user:secure_password@localhost/gate_compass
OPENAI_API_KEY=your_api_key
CORS_ORIGINS=https://yourdomain.com
DEBUG=false
LOG_LEVEL=warning
EOF
```

6. **Initialize database**:
```bash
python init_db.py
```

7. **Create systemd service** `/etc/systemd/system/gate-compass.service`:
```ini
[Unit]
Description=GATE Compass API
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/gate-compass/backend
Environment="PATH=/var/www/gate-compass/backend/venv/bin"
ExecStart=/var/www/gate-compass/backend/venv/bin/uvicorn main:app --host 127.0.0.1 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

8. **Start service**:
```bash
systemctl daemon-reload
systemctl enable gate-compass
systemctl start gate-compass
systemctl status gate-compass
```

9. **Configure Nginx** `/etc/nginx/sites-available/gate-compass`:
```nginx
server {
    listen 80;
    server_name api.yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

10. **Enable site and install SSL**:
```bash
ln -s /etc/nginx/sites-available/gate-compass /etc/nginx/sites-enabled/
nginx -t
systemctl reload nginx

# Install Certbot for SSL
apt install certbot python3-certbot-nginx -y
certbot --nginx -d api.yourdomain.com
```

## Frontend Deployment

### Option 1: Vercel (Recommended)

Vercel provides the best experience for React/Vite apps.

**Steps**:

1. **Install Vercel CLI**:
```bash
npm install -g vercel
```

2. **Deploy**:
```bash
cd frontend
vercel
```

3. **Configure Environment** (in Vercel dashboard):
   - `VITE_API_URL`: Your backend API URL (e.g., https://api.yourdomain.com)

4. **Production Deploy**:
```bash
vercel --prod
```

### Option 2: Netlify

**Steps**:

1. Create new site on [Netlify](https://netlify.com)

2. Connect GitHub repository

3. Configure **Build Settings**:
   - Base directory: `frontend`
   - Build command: `npm run build`
   - Publish directory: `frontend/dist`

4. Add **Environment Variables**:
   - `VITE_API_URL`: Your backend API URL

5. Deploy automatically on git push

### Option 3: GitHub Pages (Static Hosting)

**Note**: Requires backend to handle CORS from GitHub Pages domain.

**Steps**:

1. **Install gh-pages**:
```bash
cd frontend
npm install --save-dev gh-pages
```

2. **Add to package.json**:
```json
{
  "homepage": "https://yourusername.github.io/gate-compass",
  "scripts": {
    "predeploy": "npm run build",
    "deploy": "gh-pages -d dist"
  }
}
```

3. **Update vite.config.ts**:
```typescript
export default defineConfig({
  base: '/gate-compass/',
  // ... rest of config
})
```

4. **Deploy**:
```bash
npm run deploy
```

### Option 4: VPS (Nginx Static Hosting)

**Steps**:

1. **Build locally or on server**:
```bash
cd frontend
npm install
npm run build
```

2. **Copy dist folder to server**:
```bash
scp -r dist/* root@your-server:/var/www/gate-compass-frontend
```

3. **Configure Nginx** `/etc/nginx/sites-available/gate-compass-frontend`:
```nginx
server {
    listen 80;
    server_name yourdomain.com;
    root /var/www/gate-compass-frontend;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    # Enable gzip compression
    gzip on;
    gzip_types text/plain text/css application/json application/javascript text/xml application/xml application/xml+rss text/javascript;
}
```

4. **Enable and restart**:
```bash
ln -s /etc/nginx/sites-available/gate-compass-frontend /etc/nginx/sites-enabled/
nginx -t
systemctl reload nginx
certbot --nginx -d yourdomain.com
```

## Database Setup

### Development (SQLite)

Already configured in `.env`:
```env
DATABASE_URL=sqlite:///./gate_compass.db
```

No additional setup needed.

### Production (PostgreSQL)

#### Render Managed PostgreSQL

1. Create database from Render dashboard
2. Copy the **Internal Database URL**
3. Set as `DATABASE_URL` environment variable

#### Railway Managed PostgreSQL

1. Add PostgreSQL service: `railway add postgresql`
2. Railway auto-injects `DATABASE_URL`

#### Self-Hosted PostgreSQL

1. **Install PostgreSQL**:
```bash
apt install postgresql postgresql-contrib -y
```

2. **Create database and user**:
```bash
sudo -u postgres psql

CREATE DATABASE gate_compass;
CREATE USER gate_user WITH PASSWORD 'very_secure_password';
GRANT ALL PRIVILEGES ON DATABASE gate_compass TO gate_user;
\q
```

3. **Configure .env**:
```env
DATABASE_URL=postgresql://gate_user:very_secure_password@localhost/gate_compass
```

4. **Enable remote access** (if backend is on different server):

Edit `/etc/postgresql/14/main/postgresql.conf`:
```
listen_addresses = '*'
```

Edit `/etc/postgresql/14/main/pg_hba.conf`:
```
host    all             all             0.0.0.0/0               md5
```

Restart PostgreSQL:
```bash
systemctl restart postgresql
```

## Environment Configuration

### Backend Environment Variables

**Required**:
```env
DATABASE_URL=postgresql://user:password@host:5432/database
OPENAI_API_KEY=sk-...
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

**Optional**:
```env
DEBUG=false
LOG_LEVEL=warning
SECRET_KEY=generate-a-secure-random-key
REDIS_URL=redis://localhost:6379/0
MAX_UPLOAD_SIZE=10485760
RATE_LIMIT=100
```

### Frontend Environment Variables

Create `.env.production` in frontend directory:

```env
VITE_API_URL=https://api.yourdomain.com
VITE_APP_NAME=GATE Compass
VITE_ENABLE_ANALYTICS=true
```

## Platform-Specific Guides

### Railway Full Stack Deployment

Deploy both backend and frontend on Railway:

1. **Create new project** on Railway

2. **Deploy Backend**:
```bash
cd backend
railway init
railway add postgresql
railway variables set OPENAI_API_KEY=your_key
railway up
```

3. **Deploy Frontend**:
```bash
cd frontend
railway init
railway variables set VITE_API_URL=https://your-backend.railway.app
railway up
```

### Vercel + Railway

- **Frontend**: Deploy on Vercel (automatic from GitHub)
- **Backend**: Deploy on Railway (see above)
- **Configure**: Set `VITE_API_URL` in Vercel to Railway backend URL

### Netlify + Render

- **Frontend**: Deploy on Netlify (automatic from GitHub)
- **Backend**: Deploy on Render (see above)
- **Configure**: Set `VITE_API_URL` in Netlify to Render backend URL

## SSL/HTTPS

### Automatic SSL (Vercel, Netlify, Railway, Render)

These platforms provide automatic SSL certificates. No configuration needed.

### Manual SSL (VPS with Let's Encrypt)

```bash
# Install Certbot
apt install certbot python3-certbot-nginx -y

# Generate certificate
certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal is configured automatically
# Test renewal:
certbot renew --dry-run
```

## Monitoring and Logging

### Backend Logging

Configure in `.env`:
```env
LOG_LEVEL=warning  # Options: debug, info, warning, error, critical
```

### Application Monitoring

**Recommended Services**:
- **Sentry** (error tracking)
- **LogRocket** (session replay)
- **Datadog** (full-stack monitoring)
- **New Relic** (APM)

### Database Monitoring

**PostgreSQL**:
```bash
# Check connections
SELECT * FROM pg_stat_activity;

# Check database size
SELECT pg_size_pretty(pg_database_size('gate_compass'));

# Slow query log
ALTER DATABASE gate_compass SET log_min_duration_statement = 1000;
```

## Backup and Recovery

### Database Backups

**Automated Backups** (Railway, Render):
- Enabled by default
- Point-in-time recovery available

**Manual Backups** (VPS):

```bash
# Backup
pg_dump -U gate_user -d gate_compass > backup_$(date +%Y%m%d).sql

# Restore
psql -U gate_user -d gate_compass < backup_20240115.sql

# Automated daily backups (cron)
0 2 * * * pg_dump -U gate_user -d gate_compass > /backups/backup_$(date +\%Y\%m\%d).sql
```

### File Backups

```bash
# Backup uploaded files and data
tar -czf gate_compass_files_$(date +%Y%m%d).tar.gz /var/www/gate-compass/data

# Automated daily backups (cron)
0 3 * * * tar -czf /backups/files_$(date +\%Y\%m\%d).tar.gz /var/www/gate-compass/data
```

## Performance Optimization

### Backend

1. **Enable caching**:
```python
# Install redis
pip install redis

# Add to main.py
import redis
cache = redis.Redis(host='localhost', port=6379, db=0)
```

2. **Database connection pooling**:
```python
# In database.py
engine = create_engine(
    settings.DATABASE_URL,
    pool_size=20,
    max_overflow=40
)
```

3. **Enable compression**:
```python
# In main.py
from fastapi.middleware.gzip import GZipMiddleware
app.add_middleware(GZipMiddleware, minimum_size=1000)
```

### Frontend

1. **Enable code splitting** (already configured in Vite)

2. **Optimize images**:
```bash
npm install --save-dev vite-plugin-image-optimizer
```

3. **Enable PWA**:
```bash
npm install --save-dev vite-plugin-pwa
```

### Nginx Caching

Add to Nginx config:
```nginx
# Enable caching
proxy_cache_path /var/cache/nginx levels=1:2 keys_zone=api_cache:10m max_size=1g inactive=60m;

location /api/ {
    proxy_cache api_cache;
    proxy_cache_valid 200 10m;
    proxy_cache_valid 404 1m;
    # ... rest of proxy config
}
```

## Security Checklist

- [ ] Use HTTPS everywhere
- [ ] Set strong `SECRET_KEY` in backend
- [ ] Never commit `.env` files
- [ ] Use environment variables for all secrets
- [ ] Enable CORS only for your frontend domain
- [ ] Use strong database passwords
- [ ] Keep dependencies updated
- [ ] Enable rate limiting
- [ ] Configure CSP headers
- [ ] Regular security audits: `npm audit` and `pip check`
- [ ] Implement proper authentication/authorization
- [ ] Use prepared statements (SQLAlchemy ORM does this)
- [ ] Validate all user inputs
- [ ] Sanitize outputs

## Scaling

### Horizontal Scaling

**Backend**:
- Deploy multiple instances
- Use load balancer (Nginx, AWS ALB, Cloudflare)
- Share session state via Redis

**Frontend**:
- Use CDN (Cloudflare, AWS CloudFront)
- Automatic with Vercel/Netlify

### Vertical Scaling

**Database**:
- Upgrade to larger instance
- Enable read replicas
- Use connection pooling

**Server**:
- Increase CPU/RAM
- Optimize queries
- Add caching layer

## Troubleshooting

### Backend won't start

```bash
# Check logs
railway logs  # Railway
heroku logs --tail  # Heroku
journalctl -u gate-compass -f  # VPS systemd

# Check environment variables
railway variables  # Railway
heroku config  # Heroku
cat .env  # VPS
```

### Database connection errors

```bash
# Test connection
psql $DATABASE_URL

# Check if database exists
psql -U postgres -c "\l" | grep gate_compass

# Verify credentials in .env
```

### CORS errors

1. Check `CORS_ORIGINS` includes your frontend URL
2. Ensure HTTPS if frontend uses HTTPS
3. Include both www and non-www domains

### SSL certificate issues

```bash
# Renew certificate
certbot renew

# Check certificate expiry
certbot certificates
```

## Cost Estimation

### Free Tier Options

- **Railway**: 500 hours/month free
- **Render**: Free tier available
- **Vercel**: Unlimited for personal projects
- **Netlify**: 100GB bandwidth/month free
- **Supabase**: Free PostgreSQL tier

### Paid Options (Approximate Monthly Cost)

- **Railway**: $5-20 (backend + database)
- **Render**: $7-25 (backend + database)
- **DigitalOcean VPS**: $6-12 (basic droplet)
- **AWS EC2**: $10-30 (t3.small)
- **Vercel Pro**: $20/month
- **OpenAI API**: Pay-per-use (~$5-50 depending on usage)

## Support

For deployment issues, see:
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- [GitHub Issues](https://github.com/yourusername/gate-compass/issues)
- Platform-specific documentation

---

**Last Updated**: January 2024
**Maintained By**: GATE Compass Team
