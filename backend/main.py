from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Todo AI Native API", version="1.0.0")

# CORS settings taake Vercel se request aa sake
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Production mein yahan Vercel ka URL dalna behtar hai
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Todo AI API on Railway!"}

@app.get("/api/v1/health")
def health_check():
    return {"status": "healthy"}

# Yahan aap apne Todo routes (GET, POST) add karenge jo Neon DB se connect honge