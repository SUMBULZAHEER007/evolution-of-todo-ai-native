FROM python:3.13-slim

WORKDIR /app

# Requirements copy karein (Jo backend folder ke andar hai)
COPY requirements.txt .

# Dependencies install karein
RUN pip install --no-cache-dir -r requirements.txt

# Pura backend ka code copy karein (Backend folder ke andar ka material)
COPY . .

# Uvicorn command ko update karein (app/main.py ke raste ke mutabiq)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]