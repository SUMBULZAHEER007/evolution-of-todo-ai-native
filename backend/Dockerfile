FROM python:3.11-slim

WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY . .

# Purani line mita kar ye likhein
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]