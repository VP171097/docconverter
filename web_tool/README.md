# Document Conversion Web Tool

This is a simple Flask-based web application that provides the following capabilities:

* Convert Word (`.docx`) → PDF
* Convert PDF → Word (`.docx`)
* Merge multiple PDF files together
* Unlock (remove password) from PDF files
* Split PDFs by page range
* Rotate pages within a PDF
* Compress PDFs (basic stream compression)
* Add a watermark PDF to each page

Additional features can be added by expanding `utils.py` and wiring up new routes/forms.

## Setup

1. Ensure you have a Python virtual environment activated in this workspace.
2. **Install LibreOffice** (required for Word→PDF conversion):
   - **Windows**: Download from https://www.libreoffice.org/download/ and install
   - **macOS**: `brew install libreoffice`
   - **Linux**: `sudo apt-get install libreoffice` (Ubuntu/Debian) or equivalent for your distro

3. Install Python dependencies:

```bash
pip install -r web_tool/requirements.txt
```

4. Run the server:

```bash
python web_tool/app.py
```

4. Open a browser at <http://localhost:5000> and use the forms to upload documents and perform conversions.

## Notes

* Temporary files are saved to the system temp directory; they are not automatically cleaned up.
* The app is intentionally minimal and intended as a starting point for a more fully featured web tool.

## Additional Notes

* **Temporary storage & cleanup** – uploads are written to `web_tool/uploads` and removed automatically once the response is sent. No data is persisted.
* **Security & limits** – the Flask configuration limits uploads to 50 MB and only accepts `.pdf`/`.docx` extensions. Input is sanitized with `secure_filename` and basic validation.
* **Production concerns** – consider concurrency handling, authentication, HTTPS, virus scanning, and tighter file validation before deploying.

## Deployment

This application is ready for **production deployment**! 

The app includes:
- ✅ Gunicorn WSGI server (production-ready)
- ✅ Procfile for easy cloud deployment
- ✅ Environment-based configuration
- ✅ Security headers and input validation

**Hosting options** (all have free tiers):
- **Render** (Recommended) - https://render.com - Free tier with hibernation, $7/month for always-on
- **Railway.app** - https://railway.app - $5/month free credits
- **PythonAnywhere** - https://pythonanywhere.com - Free beginner plan
- **Replit** - https://replit.com - Instant deployment, free tier
- **AWS/Google Cloud/Azure** - Enterprise options

See [../DEPLOYMENT.md](../DEPLOYMENT.md) for step-by-step deployment instructions.

## Optional React Frontend

You can replace the simple server-rendered HTML with a React (or Angular) single-page
application featuring drag‑and‑drop, progress bars, and more interactive UI elements.
A minimal React template has been scaffolded under `web_tool/frontend`:

1. **Install dependencies** (requires Node.js/npm):

   ```bash
   cd web_tool/frontend
   npm install
   ```

2. **Development**: run `npm run dev` to start Vite’s dev server; open http://localhost:5173 and
   point API requests to your Flask backend (e.g. http://localhost:5000).

3. **Production build**:

   ```bash
   npm run build
   ```

   The compiled assets will be written to `web_tool/dist`.
   Configure Flask to serve static files from there (e.g., set
   `app = Flask(__name__, static_folder='web_tool/dist', template_folder='web_tool/dist')`).

4. **Drag‑and‑drop & progress**: the sample `App.jsx` demonstrates a file drop zone and an
   `XMLHttpRequest` upload with `onprogress` updates. You can adapt this component to call
   any of the Flask endpoints.

5. **Cleanup**: the backend still deletes uploaded files after responding; the
   frontend merely sends/receives the data and does not store anything locally.

For Angular or other frameworks you’d follow a similar pattern—build the frontend, then
serve the static output from Flask and communicate via REST endpoints.
