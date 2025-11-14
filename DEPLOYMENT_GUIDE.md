# BrandPulse Deployment Guide

This guide walks you through deploying BrandPulse to production.

## Quick Deployment Overview

- **Frontend**: Deploy to Vercel (recommended) or Netlify
- **Backend**: Deploy to Railway, Render, or Fly.io
- **Database**: Use Supabase (already configured)

## Prerequisites

- GitHub account
- Vercel account (free tier)
- Railway or Render account (free tier)
- All API keys configured (see API_SETUP_GUIDE.md)

---

## Part 1: Deploy Backend

### Option A: Railway (Recommended - Easiest)

Railway provides free hosting with automatic deployments.

#### Steps:

1. **Sign Up for Railway**
   - Go to https://railway.app/
   - Click "Login" and sign in with GitHub

2. **Create New Project**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Authorize Railway to access your GitHub
   - Select your `brandpulse` repository

3. **Configure Backend Service**
   - Railway will detect your backend folder
   - Click "Add variables" and add these environment variables:
     ```
     SUPABASE_URL=<your_supabase_url>
     SUPABASE_ANON_KEY=<your_supabase_anon_key>
     NEWSAPI_KEY=<your_newsapi_key>
     REDDIT_CLIENT_ID=<your_reddit_client_id>
     REDDIT_CLIENT_SECRET=<your_reddit_client_secret>
     REDDIT_USER_AGENT=brandpulse:v1.0
     BRAND_KEYWORDS=zomato,ZomatoIndia
     PORT=8000
     ```

4. **Set Start Command**
   - In Settings → Deploy, set the start command to:
     ```
     uvicorn app.main:app --host 0.0.0.0 --port $PORT
     ```

5. **Deploy**
   - Railway will automatically build and deploy
   - You'll get a URL like: `https://your-app.up.railway.app`
   - Copy this URL - you'll need it for the frontend

### Option B: Render

1. **Sign Up for Render**
   - Go to https://render.com/
   - Sign up with GitHub

2. **Create New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Set:
     - **Name**: `brandpulse-api`
     - **Root Directory**: `backend`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

3. **Add Environment Variables**
   - In the "Environment" tab, add all variables from the Railway section above

4. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment (5-10 minutes)
   - Copy your service URL

---

## Part 2: Deploy Frontend

### Vercel Deployment (Recommended)

Vercel provides the easiest React deployment with automatic builds.

#### Steps:

1. **Sign Up for Vercel**
   - Go to https://vercel.com/
   - Click "Sign Up" and use GitHub

2. **Import Project**
   - Click "Add New..." → "Project"
   - Select your `brandpulse` repository
   - Vercel will auto-detect it's a Vite project

3. **Configure Project**
   - **Root Directory**: Leave as root (default)
   - **Framework Preset**: Vite
   - **Build Command**: `npm run build` (auto-detected)
   - **Output Directory**: `dist` (auto-detected)

4. **Add Environment Variable**
   - Click "Environment Variables"
   - Add:
     ```
     Name: VITE_API_URL
     Value: <your_backend_url_from_railway>
     ```
     Example: `https://brandpulse-api.up.railway.app`

5. **Deploy**
   - Click "Deploy"
   - Wait 2-3 minutes
   - You'll get a URL like: `https://brandpulse.vercel.app`

6. **Test Your Deployment**
   - Visit your Vercel URL
   - The dashboard should load and show live data
   - Check browser console for any errors

---

## Part 3: Custom Domain (Optional)

### Add Custom Domain to Vercel

1. Go to your project settings in Vercel
2. Navigate to "Domains"
3. Add your custom domain (e.g., `brandpulse.com`)
4. Follow Vercel's DNS configuration instructions
5. Wait for SSL certificate to provision (automatic)

### Add Custom Domain to Railway

1. Go to your service settings in Railway
2. Navigate to "Settings" → "Domains"
3. Add custom domain
4. Update your DNS records as instructed

---

## Part 4: Post-Deployment Checklist

### Verify Backend

1. **Health Check**
   ```bash
   curl https://your-backend-url.up.railway.app/health
   ```
   Should return: `{"status":"ok","service":"BrandPulse"}`

2. **Test API Endpoints**
   ```bash
   curl https://your-backend-url.up.railway.app/stats
   curl https://your-backend-url.up.railway.app/mentions?limit=10
   ```

3. **Check Logs**
   - In Railway/Render dashboard, view deployment logs
   - Look for:
     - "Starting NewsAPI poller..."
     - "Starting Reddit poller..."
     - No error messages

### Verify Frontend

1. **Load Dashboard**
   - Visit your Vercel URL
   - Dashboard should load within 2-3 seconds

2. **Check Real-time Updates**
   - Look for the green "Live" indicator in the header
   - New mentions should appear automatically

3. **Test Filters**
   - Click different source filters (All, News, Reddit)
   - Click sentiment filters (All, Positive, Negative)
   - Verify data updates correctly

### Verify Database

1. **Check Supabase Dashboard**
   - Log in to https://app.supabase.com/
   - Navigate to your project → Table Editor
   - Verify `mentions` table has data
   - Check `alerts` table (may be empty initially)

2. **Monitor Real-time Activity**
   - Watch mentions table refresh
   - New rows should appear every 2-3 minutes

---

## Part 5: Monitoring & Maintenance

### Set Up Monitoring

1. **Railway/Render Monitoring**
   - Both platforms provide basic monitoring dashboards
   - Check CPU, memory, and request metrics
   - Set up email alerts for downtime

2. **Supabase Monitoring**
   - Monitor database size (free tier: 500MB)
   - Check query performance in Supabase dashboard

### Regular Maintenance

1. **Weekly Tasks**
   - Check for errors in deployment logs
   - Verify data is being ingested correctly
   - Monitor API rate limits (NewsAPI: 100/day free tier)

2. **Monthly Tasks**
   - Review database growth
   - Update dependencies if needed
   - Check for security updates

### Scaling Considerations

**When to Upgrade:**

- **Frontend (Vercel)**:
  - Free tier handles 100GB bandwidth/month
  - Upgrade if you exceed this

- **Backend (Railway)**:
  - Free tier: $5/month credit
  - Upgrade if your app uses more resources

- **Database (Supabase)**:
  - Free tier: 500MB database, 2GB bandwidth
  - Upgrade if you store more than ~50,000 mentions

---

## Troubleshooting Deployment

### Backend Issues

**"Application failed to start"**:
- Check environment variables are set correctly
- Verify `requirements.txt` includes all dependencies
- Check logs for specific error messages

**"Database connection failed"**:
- Verify SUPABASE_URL and SUPABASE_ANON_KEY are correct
- Check Supabase project is not paused

**"Out of memory"**:
- sentence-transformers models can be large
- Use smaller model: `all-MiniLM-L6-v2` (already configured)
- Upgrade hosting plan if needed

### Frontend Issues

**"Cannot connect to API"**:
- Verify VITE_API_URL is set correctly in Vercel
- Check backend is deployed and running
- Verify CORS is enabled (already configured)

**"Build failed"**:
- Check for TypeScript errors: `npm run typecheck`
- Clear node_modules and reinstall: `npm install`

### Database Issues

**"Table not found"**:
- Verify migrations were applied
- Check tables exist in Supabase Table Editor

**"Too many connections"**:
- Supabase free tier: 60 concurrent connections
- Ensure connections are being closed properly

---

## Rollback Procedure

If deployment fails or causes issues:

### Vercel (Frontend)

1. Go to project dashboard
2. Navigate to "Deployments"
3. Find previous working deployment
4. Click "..." → "Promote to Production"

### Railway (Backend)

1. Go to deployment history
2. Find previous working deployment
3. Click "Redeploy"

---

## Cost Estimate

### Free Tier Usage:

- **Supabase**: Free (500MB database)
- **Railway**: $5/month credit (usually sufficient)
- **Vercel**: Free (generous bandwidth)
- **NewsAPI**: Free (100 requests/day)
- **Reddit API**: Free (unlimited)

**Total: $0/month** for moderate usage

### Paid Tier (if needed):

- **Supabase Pro**: $25/month (8GB database)
- **Railway Pro**: $20/month (more resources)
- **Vercel Pro**: $20/month (if needed)
- **NewsAPI**: $449/month (business tier)

**Recommendation**: Start with free tiers, upgrade only if necessary.

---

## Security Best Practices

1. **Never commit `.env` files** to GitHub
2. **Use environment variables** for all secrets
3. **Enable Supabase Row Level Security** (already configured)
4. **Keep dependencies updated**: `pip list --outdated`
5. **Monitor for suspicious activity** in logs

---

## Next Steps After Deployment

1. **Share the URL** with users/judges/team
2. **Monitor the dashboard** for a few hours to ensure stability
3. **Document any issues** in GitHub issues
4. **Set up alerts** for downtime (optional)
5. **Consider adding authentication** for production use

---

## Support

If you encounter issues during deployment:

1. Check the troubleshooting section above
2. Review platform documentation:
   - Railway: https://docs.railway.app/
   - Render: https://render.com/docs
   - Vercel: https://vercel.com/docs
3. Check deployment logs for specific errors
4. Open a GitHub issue with error details

---

**Congratulations!** Your BrandPulse application is now live and monitoring brand mentions in real-time!
