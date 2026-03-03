# DocConverter - Deployment Guide

Your Flask application is ready to be deployed! Here are several easy hosting options:

## Option 1: Render (Recommended - Free Tier Available) ⭐

Render is simple, fast, and has a generous free tier.

### Steps:

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/docconverter.git
   git push -u origin main
   ```

2. **Create Render Account**
   - Go to https://render.com
   - Sign up with GitHub
   - Connect your GitHub account

3. **Deploy**
   - Click "New +"
   - Select "Web Service"
   - Connect your `docconverter` repository
   - Set Name: `docconverter`
   - Set Build Command: `pip install -r web_tool/requirements.txt`
   - Set Start Command: `gunicorn -w 4 -b 0.0.0.0:$PORT web_tool.app:app`
   - Select "Free" plan
   - Click "Create Web Service"

4. **Wait** - Deployment takes 2-3 minutes. Your app will be live at `https://docconverter.onrender.com`

**Note:** Free tier apps spin down after 15 minutes of inactivity. Upgrade to Starter ($7/month) for always-on.

---

## Option 2: Railway.app (Free Credits)

Railway gives you $5/month free credits.

### Steps:

1. **Connect to GitHub** (same as above)
2. Go to https://railway.app
3. Sign up with GitHub
4. Click "New Project"
5. Select "Deploy from GitHub"
6. Choose your `docconverter` repo
7. Railway detects Python automatically
8. Add environment variables if needed
9. **Deploy** - live in seconds!

---

## Option 3: PythonAnywhere (Free Beginner Plan)

Python-specific hosting with easy setup.

### Steps:

1. Go to https://pythonanywhere.com
2. Create free account
3. Go to "Web" tab
4. Click "Add a new web app"
5. Choose "Flask" and "Python 3.11"
6. Upload your code via GitHub:
   ```bash
   mkvirtualenv --python=/usr/bin/python3.11 mysite
   pip install -r requirements.txt
   ```
7. Edit WSGI file to point to `web_tool/app:app`
8. Reload app
9. Live at `https://your_username.pythonanywhere.com`

---

## Option 4: Replit

Fastest way to get online - no setup needed!

### Steps:

1. Go to https://replit.com
2. Click "Create"
3. Select "Import from GitHub"
4. Paste your GitHub repo URL
5. Replit auto-detects Flask
6. Click "Run"
7. Your app is live!

---

## Option 5: Docker + Cloud Run / AWS Lambda

For more control and scalability.

### Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLASK_APP=web_tool/app.py

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8080", "web_tool.app:app"]
```

### Deploy to Google Cloud Run:

```bash
gcloud run deploy docconverter \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

---

## Environment Variables

If you deploy to a platform, you may need to set:

```bash
FLASK_ENV=production
FLASK_DEBUG=0
```

---

## Important Notes

### LibreOffice Dependency
All platforms except PythonAnywhere have LibreOffice pre-installed. For custom deployments:

**On Render/Railway:** LibreOffice is available in the base image.

**On PythonAnywhere:** Use their terminal to install:
```bash
sudo apt-get install libreoffice
```

**For Docker:** Add to Dockerfile:
```dockerfile
RUN apt-get update && apt-get install -y libreoffice && rm -rf /var/lib/apt/lists/*
```

---

## File Size Limits

- **Render**: 4.5 GB per project
- **Railway**: Depends on plan
- **PythonAnywhere**: 512 MB free tier
- **Replit**: 5 GB

You may need to increase upload limits in `app.py`:
```python
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB
```

---

## Recommended Next Steps

1. **Choose a platform** (Render is easiest)
2. **Push code to GitHub**
3. **Deploy** (takes 2-5 minutes)
4. **Test** - upload a file and verify it works
5. **Upgrade plan** if you need always-on availability

---

## Troubleshooting

### Deployment fails?
- Check logs on the platform console
- Ensure `Procfile` is in root directory
- Verify `requirements.txt` lists all dependencies
- Check Python version compatibility

### App crashes after deploy?
- View logs: usually visible in platform dashboard
- Common issue: Missing LibreOffice (see above)
- Check file upload folder permissions

### App is slow?
- Upgrade to paid plan for better resources
- Consider caching or CDN for static files

---

## Support  

For specific platform issues, check their docs:
- Render: https://render.com/docs
- Railway: https://docs.railway.app
- PythonAnywhere: https://help.pythonanywhere.com
- Replit: https://replit.com/learn
