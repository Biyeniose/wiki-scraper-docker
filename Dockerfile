FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies (if needed for web scraping)
RUN apt-get update && apt-get install -y \
    curl \
    wget \
    gnupg \
    unzip \
    && rm -rf /var/lib/apt/lists/*
    
# Copy entire project
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create output directories
#RUN mkdir -p /app/output /app/logs

# Set Python path so imports work correctly
ENV PYTHONPATH="/app"

# Default command
CMD ["python", "-c", "print('scraper container ready. Specify script to run.')"]




