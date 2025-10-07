# PhishHunt Deployment Guide

## 🚀 Quick Deploy Options

### Option 1: Heroku (Recommended - Free)

#### Prerequisites:
- GitHub account
- Heroku account (free at heroku.com)

#### Steps:

1. **Push your code to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial PhishHunt deployment"
   git branch -M main
   git remote add origin https://github.com/yourusername/phishhunt.git
   git push -u origin main
   ```

2. **Deploy to Heroku:**
   ```bash
   # Install Heroku CLI from https://devcenter.heroku.com/articles/heroku-cli
   
   # Login to Heroku
   heroku login
   
   # Create Heroku app
   heroku create your-phishhunt-app
   
   # Set environment variables
   heroku config:set FLASK_ENV=production
   
   # Deploy
   git push heroku main
   
   # Open your app
   heroku open
   ```

3. **Alternative: Deploy via Heroku Dashboard:**
   - Go to https://dashboard.heroku.com
   - Click "New" → "Create new app"
   - Connect to your GitHub repository
   - Enable automatic deploys
   - Deploy!

### Option 2: Railway (Free Tier Available)

#### Steps:

1. **Go to Railway:**
   - Visit https://railway.app
   - Sign up with GitHub

2. **Deploy:**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your PhishHunt repository
   - Railway will auto-detect Python and deploy

3. **Configure:**
   - Set environment variables if needed
   - Your app will be live at `https://your-app-name.railway.app`

### Option 3: Render (Free Tier Available)

#### Steps:

1. **Go to Render:**
   - Visit https://render.com
   - Sign up with GitHub

2. **Create Web Service:**
   - Click "New" → "Web Service"
   - Connect your GitHub repository
   - Use these settings:
     - **Build Command:** `pip install -r requirements-heroku.txt`
     - **Start Command:** `gunicorn app:app`
     - **Python Version:** 3.9

3. **Deploy:**
   - Click "Create Web Service"
   - Render will build and deploy automatically

### Option 4: PythonAnywhere (Free Tier Available)

#### Steps:

1. **Sign up at PythonAnywhere:**
   - Go to https://www.pythonanywhere.com
   - Create a free account

2. **Upload your code:**
   - Use the Files tab to upload your project files
   - Or clone from GitHub using the Bash console

3. **Configure Web App:**
   - Go to Web tab
   - Click "Add a new web app"
   - Choose "Flask"
   - Set the path to your `app.py` file

4. **Install dependencies:**
   ```bash
   pip3.9 install --user -r requirements-heroku.txt
   ```

### Option 5: Vercel (Free Tier Available)

#### Steps:

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Create vercel.json:**
   ```json
   {
     "version": 2,
     "builds": [
       {
         "src": "app.py",
         "use": "@vercel/python"
       }
     ],
     "routes": [
       {
         "src": "/(.*)",
         "dest": "app.py"
       }
     ]
   }
   ```

3. **Deploy:**
   ```bash
   vercel
   ```

## 🔧 Configuration Files

### For Heroku/Railway/Render:
- Use `requirements-heroku.txt`
- Use `Procfile`
- Use `app.py` as entry point

### For PythonAnywhere:
- Use `requirements-minimal.txt`
- Use `web_app.py` directly

## 🌐 Custom Domain (Optional)

### Heroku:
```bash
heroku domains:add yourdomain.com
# Then configure DNS to point to your Heroku app
```

### Railway:
- Go to your project settings
- Add custom domain
- Configure DNS

## 📊 Monitoring & Logs

### Heroku:
```bash
# View logs
heroku logs --tail

# View app info
heroku info
```

### Railway:
- Logs are available in the dashboard
- Real-time monitoring included

## 🔒 Environment Variables

Set these in your deployment platform:

```bash
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
```

## 🚨 Troubleshooting

### Common Issues:

1. **Build Fails:**
   - Check `requirements-heroku.txt` for compatibility
   - Ensure all dependencies are listed

2. **App Crashes:**
   - Check logs for errors
   - Verify all imports work

3. **Static Files Not Loading:**
   - Ensure `static/` folder is included
   - Check file paths in templates

4. **Database Issues:**
   - PhishHunt doesn't use a database, so this shouldn't occur

## 📈 Scaling

### Free Tiers:
- **Heroku:** 550-1000 dyno hours/month
- **Railway:** $5 credit monthly
- **Render:** 750 hours/month
- **PythonAnywhere:** 1 web app, 3 months

### Paid Upgrades:
- All platforms offer paid plans for more resources
- Consider upgrading if you get significant traffic

## 🎯 Recommended Deployment Order:

1. **Start with Heroku** (easiest)
2. **Try Railway** (modern, good free tier)
3. **Use Render** (reliable, good documentation)
4. **Consider PythonAnywhere** (if you prefer traditional hosting)

## 📝 Post-Deployment Checklist:

- [ ] App loads without errors
- [ ] URL analysis works
- [ ] Web interface is responsive
- [ ] Static files (CSS/JS) load correctly
- [ ] API endpoints respond
- [ ] Custom domain works (if configured)
- [ ] SSL certificate is active
- [ ] Monitoring is set up

## 🔄 Updates:

To update your deployed app:
```bash
git add .
git commit -m "Update PhishHunt"
git push heroku main  # or your platform's equivalent
```

Your PhishHunt app will be live and accessible worldwide! 🌍
