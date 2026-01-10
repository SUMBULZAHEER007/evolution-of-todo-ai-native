"""
Todo Application - Hackathon II Entry Point

This application follows a phased approach as outlined in the hackathon requirements:
- Phase 1: In-Memory CLI Todo with Python 3.13
- Phase 2: Full-Stack Evolution with FastAPI, Next.js, and Neon DB
- Phase 3: AI-Native Integration using LangGraph and Urdu/English support

This main.py file serves as the entry point for the entire project.
For local development: python main.py
For production deployment: uvicorn main:app --host 0.0.0.0 --port $PORT
"""

import os
import sys
from pathlib import Path

# Add the backend directory to the Python path so we can import the app
backend_path = str(Path(__file__).parent / "backend")
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

# Import the main FastAPI app from the backend
from app.main import app


# For Railway deployment, we just need to expose the FastAPI app
# The server will be started by the platform using uvicorn
if __name__ == "__main__":
    # For local development, we can still run it directly
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(
        "app.main:app",  # This refers to the backend's app
        host="0.0.0.0",
        port=port,
        reload=True
    )