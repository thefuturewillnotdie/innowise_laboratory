# Use a lightweight Python base image
FROM python:3.14-slim

# Set working directorey inside the container
WORKDIR /app

# Install UV package manager
RUN pip install --no-cache-dir uv

# Copy dependency files first
COPY pyproject.toml uv.lock /app/

# Install project dependencies
RUN uv pip install --system -r pyproject.toml

# Copy application source code
COPY app/ /app/

# Run FastAPI with Uvicorn
CMD [ "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000" ]