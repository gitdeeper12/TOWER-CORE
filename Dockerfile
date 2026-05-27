# TOWER-CORE Dockerfile
# A Critical Framework for Structural Integrity Assessment in Vertical Tower Systems

FROM python:3.11-slim

LABEL maintainer="Samir Baladi <gitdeeper@gmail.com>"
LABEL description="TOWER-CORE: Structural Integrity Assessment for Vertical Tower Systems"
LABEL version="1.0.0"
LABEL domain="Structural Safety & Reliability Engineering"
LABEL series="TOWER-SAFETY-01"

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .
COPY requirements-dev.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Install the package in development mode
RUN pip install -e .

# Expose Streamlit port
EXPOSE 8501

# Set environment variables
ENV TOWER_CORE_VIZ_ENABLED=true
ENV TOWER_CORE_VIZ_PORT=8501
ENV TOWER_CORE_LOG_LEVEL=INFO

# Run the dashboard by default
CMD ["streamlit", "run", "examples/streamlit_dashboard.py", "--server.port=8501", "--server.address=0.0.0.0"]
