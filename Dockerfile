FROM python:3.11-slim

# Set a working directory
WORKDIR /app

# Ensure pip is up-to-date
RUN pip install --no-cache-dir --upgrade pip

# Copy requirements first for caching
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . /app

# Create non-root user (optional)
RUN useradd --create-home appuser || true
USER appuser

ENV PYTHONUNBUFFERED=1

# Default command shows CLI help; override to run commands
CMD ["python", "main.py"]
