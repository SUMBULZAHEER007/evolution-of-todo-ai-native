from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Todo AI API", version="1.0.0")

# CORS Settings (Vercel se connect karne ke liye zaroori hai)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Server is running! Check /docs for API documentation."}

@app.get("/health")
def health_check():
    return {"status": "Backend is healthy"}

# Yahan se aapke Todo routes shuru honge