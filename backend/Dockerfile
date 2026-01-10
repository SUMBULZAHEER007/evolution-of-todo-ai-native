FROM python:3.11-slim

WORKDIR /app

# Requirements file copy karein (jo backend folder ke root mein hai)
COPY requirements.txt .

# Dependencies install karein
RUN pip install --no-cache-dir -r requirements.txt

# Pura backend ka code copy karein
COPY . .

# Ab hum 'app' folder se main run karenge kyunki 'src' khatam ho chuka hai
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]