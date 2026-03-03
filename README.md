# 🔄 DocConverter - Professional PDF & Word Processing Tool

A fast, free, web-based document processing tool inspired by ilovepdf.com. Convert between Word and PDF, merge, split, rotate, compress, watermark, and unlock files - all without storing any data.

**Live Demo:** _(Deploy to get a live link)_

## ✨ Features

- 📄 **Word ↔ PDF** - Convert between formats with perfect formatting
- 🔗 **Merge PDFs** - Combine multiple files into one
- 🔓 **Unlock PDF** - Remove password protection
- ✂️ **Split PDF** - Extract specific page ranges
- 🔄 **Rotate PDF** - Rotate pages by any angle
- 📦 **Compress PDF** - Reduce file size
- 💧 **Watermark** - Add overlay to pages

## 🎯 Quick Start

### Local Development

```bash
# Clone or download this repository
cd xmlToPdf

# Install LibreOffice (required for Word→PDF)
# Windows: https://www.libreoffice.org/download/
# macOS: brew install libreoffice
# Linux: sudo apt-get install libreoffice

# Setup Python environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r web_tool/requirements.txt

# Run the server
python web_tool/app.py

# Open your browser
# http://localhost:5000
```

### Deploy to Cloud (Free Options)

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions:

- **[Render](https://render.com)** ⭐ (Recommended - Free tier)
  ```bash
  1. Push to GitHub
  2. Connect Render
  3. Deploy in 2 minutes
  ```

- **[Railway.app](https://railway.app)** (Free $5/month credits)
- **[PythonAnywhere](https://pythonanywhere.com)** (Free beginner plan)
- **[Replit](https://replit.com)** (Instant - no setup)

## 📁 Project Structure

```
xmlToPdf/
├── web_tool/
│   ├── app.py              # Flask application
│   ├── utils.py            # Core conversion functions
│   ├── requirements.txt     # Python dependencies
│   ├── templates/
│   │   └── index.html      # Modern UI (ilovepdf-like)
│   ├── uploads/            # Temporary file storage
│   └── frontend/           # Optional React frontend
├── Procfile                # Deployment config
├── runtime.txt             # Python version
├── DEPLOYMENT.md           # Hosting guide
├── .gitignore              # Git ignore rules
└── README.md              # This file
```

## 🚀 Deployment

### 30-Second Deploy to Render (Free)

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial"
   git push -u origin main
   ```

2. **Go to [render.com](https://render.com)**
   - Sign up → Connect GitHub → Select repo
   - Build: `pip install -r web_tool/requirements.txt`
   - Start: `gunicorn -w 4 -b 0.0.0.0:$PORT web_tool.app:app`
   - Deploy!

3. **Your site is live!** 🎉
   - Visit `https://docconverter.onrender.com`

See [DEPLOYMENT.md](DEPLOYMENT.md) for more platforms and detailed instructions.

## 🔒 Security & Privacy

- ✅ **No storage** - Files processed and deleted immediately
- ✅ **No tracking** - No analytics or user data collection
- ✅ **Input validation** - File type and size restrictions
- ✅ **Secure filenames** - Protection against path traversal attacks

## 🛠️ Technologies

- **Backend**: Flask (Python)
- **PDF Processing**: PyPDF2, pdf2docx
- **Word→PDF**: LibreOffice (headless mode)
- **Frontend**: Modern HTML, CSS, JavaScript
- **Optional**: React with Vite
- **Deployment**: Gunicorn, Docker

## 📋 Requirements

- Python 3.11+
- LibreOffice (for Word→PDF conversion)
- Modern web browser

## 🐛 Troubleshooting

### "LibreOffice not found"
Make sure LibreOffice is installed and in your PATH.

### Upload fails on deployment
- Check file size limit in `web_tool/app.py`
- Verify LibreOffice is installed on the server
- Check platform logs for errors

### App crashes after deployment
View logs in your hosting platform's dashboard to debug.

## 📚 Documentation

- [Local Setup Guide](web_tool/README.md)
- [Deployment Guide](DEPLOYMENT.md)
- [React Frontend Guide](web_tool/frontend/) (optional)

## 🤝 Contributing

Pull requests welcome! Areas for improvement:

- [ ] Image to PDF
- [ ] PDF form filling
- [ ] OCR capabilities
- [ ] Batch processing
- [ ] Advanced scheduling
- [ ] API for integrations

## 📄 License

Free to use and modify for personal/commercial projects.

## 🙋 Questions?

Check the docs or check the code - it's straightforward Flask!

---

**Made with 💜 - Deploy to production in minutes!**
