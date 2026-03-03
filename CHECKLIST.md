# 🚀 Pre-Deployment Checklist

Use this checklist before deploying to production:

## Security

- [ ] Generate a strong random `SECRET_KEY` and set via environment variable
- [ ] Set `FLASK_ENV=production` and `FLASK_DEBUG=0`
- [ ] Update upload size limits if needed (`MAX_CONTENT_LENGTH`)
- [ ] Configure HTTPS/SSL certificate on hosting platform
- [ ] Review file extension whitelist (currently `.pdf` and `.docx`)
- [ ] Add rate limiting if expecting high traffic
- [ ] Check CORS headers if serving API to frontend

## Performance

- [ ] Set appropriate Gunicorn worker count (default: 4)
- [ ] Configure timeout for long conversions (default: 120 seconds)
- [ ] Enable gzip compression in reverse proxy
- [ ] Consider CDN for static assets
- [ ] Monitor disk space (uploads folder)
- [ ] Set up log aggregation/monitoring

## Infrastructure

- [ ] LibreOffice installed on server (included in Docker)
- [ ] Adequate RAM (1GB minimum, 2GB recommended)
- [ ] Adequate disk space (SSD preferred)
- [ ] Automatic cleanup of orphaned files (optional)
- [ ] Backup strategy if storing logs/metrics

## Configuration

- [ ] Copy `.env.example` → `.env`
- [ ] Fill in all required environment variables
- [ ] Test locally with `gunicorn` before deploying
- [ ] Verify all features work after deployment
- [ ] Set up monitoring/alerting

## Testing

- [ ] Test Word → PDF conversion
- [ ] Test PDF → Word conversion
- [ ] Test file upload with max size limit
- [ ] Test error handling (invalid files, etc.)
- [ ] Test on mobile browsers
- [ ] Load testing under expected traffic

## Deployment (Choose One)

### Render (Easiest)
- [ ] Push to GitHub
- [ ] Connect Render account
- [ ] Set up environment variables
- [ ] Deploy
- [ ] Test live URL

### Docker
- [ ] Build image: `docker build -t docconverter .`
- [ ] Test locally: `docker run -p 5000:8080 docconverter`
- [ ] Push to registry (Docker Hub, ECR, etc.)
- [ ] Deploy to cloud (ECS, Kubernetes, etc.)

### VPS (Advanced)
- [ ] SSH to server
- [ ] Clone repository
- [ ] Install system dependencies (LibreOffice, etc.)
- [ ] Set up Python virtual environment
- [ ] Install Python dependencies
- [ ] Set up systemd service file
- [ ] Configure nginx reverse proxy
- [ ] Set up SSL with Let's Encrypt
- [ ] Start service and verify

## Post-Deployment

- [ ] Verify all features work
- [ ] Check logs for errors
- [ ] Monitor uptime/performance
- [ ] Set up auto-restart on crashes
- [ ] Monitor disk usage
- [ ] Plan maintenance windows
- [ ] Document deployment for future reference

## Optional Enhancements

- [ ] Add analytics/monitoring
- [ ] Set up email alerts
- [ ] Add usage metrics
- [ ] Implement authentication (if needed)
- [ ] Add payment integration (if commercial)
- [ ] Set up staging environment
- [ ] Implement blue-green deployment

---

**Ready to deploy? Pick your platform:**
- [Render Guide](DEPLOYMENT.md#option-1-render-recommended---free-tier-available-)
- [Railway Guide](DEPLOYMENT.md#option-2-railwayapp-free-credits)
- [PythonAnywhere Guide](DEPLOYMENT.md#option-3-pythonanywhere-free-beginner-plan)
- [Docker Guide](DEPLOYMENT.md#option-5-docker--cloud-run--aws-lambda)
