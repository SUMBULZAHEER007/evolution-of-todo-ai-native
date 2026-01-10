FROM python:3.11-slim

WORKDIR /app

# Requirements file copy karein (jo backend folder ke root mein hai)
COPY requirements.txt .

# Dependencies install karein
RUN pip install --no-cache-dir -r requirements.txt

# Pura backend ka code copy karein
COPY . .

# Purani line ko delete karke ye likhein:
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]