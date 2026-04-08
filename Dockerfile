# Use a lightweight official image
FROM python:3.11-slim

# Set environment variables for better logging and behavior
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# Create a non-root user first
RUN useradd -m myuser

# Install dependencies first (better caching)
COPY --chown=myuser:myuser requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code and ensure the user owns it
COPY --chown=myuser:myuser . .

# Switch to non-root user
USER myuser

# Expose the port
EXPOSE 8080

# Run using module mode to ensure local imports work
CMD ["python", "-m", "app.main"]