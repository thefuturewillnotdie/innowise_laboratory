# Use a lightweight base image
FROM python:3.14-slim

# Prevent Python from writing .pyc files and 
# ensure logs are flushed immediately
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Set working directory inside the container
WORKDIR /app

# Install UV package manager
RUN pip install --no-cache-dir uv

# Copy dependency files first
COPY pyproject.toml uv.lock ./

# Install project dependencies
RUN uv pip install --system -r pyproject.toml

# Copy application source code
COPY main.py .

# Expose application port
EXPOSE 8000

# Run FastAPI with Uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]