FROM python:3.11-slim

# Install LibreOffice and dependencies
RUN apt-get update && apt-get install -y \
    libreoffice \
    libreoffice-calc \
    libreoffice-draw \
    libreoffice-impress \
    libreoffice-writer \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements and install
COPY web_tool/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir gunicorn

# Copy application
COPY . .

# Create uploads directory
RUN mkdir -p web_tool/uploads

# Expose port
EXPOSE 8080

# Environment variables
ENV FLASK_APP=web_tool/app.py
ENV FLASK_ENV=production
ENV FLASK_DEBUG=0
ENV PORT=8080

# Run with Gunicorn
CMD ["gunicorn", "--workers=4", "--bind=0.0.0.0:8080", "--timeout=120", "--access-logfile=-", "--error-logfile=-", "web_tool.app:app"]
