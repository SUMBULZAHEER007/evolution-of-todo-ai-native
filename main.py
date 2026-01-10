"""
Todo Application - Hackathon II Entry Point

This application follows a phased approach as outlined in the hackathon requirements:
- Phase 1: In-Memory CLI Todo with Python 3.13
- Phase 2: Full-Stack Evolution with FastAPI, Next.js, and Neon DB
- Phase 3: AI-Native Integration using LangGraph and Urdu/English support

This main.py file serves as the entry point for the entire project.
"""

import argparse
import subprocess
import sys
import os
from pathlib import Path


def run_phase_1():
    """Run Phase 1: In-Memory CLI Todo Application"""
    print("Starting Phase 1: In-Memory CLI Todo Application")
    cli_path = Path(__file__).parent / "backend" / "src" / "main.py"
    
    if cli_path.exists():
        # Run the CLI application
        subprocess.run([sys.executable, str(cli_path)])
    else:
        print(f"Error: Phase 1 CLI application not found at {cli_path}")
        return False
    
    return True


def run_phase_2():
    """Run Phase 2: FastAPI Backend Server"""
    print("Starting Phase 2: FastAPI Backend Server")
    backend_main = Path(__file__).parent / "backend" / "main.py"
    
    if backend_main.exists():
        # Run the backend server
        subprocess.run([sys.executable, "-m", "uvicorn", "backend.app.main:app", "--reload", "--port", "8000"])
    else:
        print(f"Error: Phase 2 backend application not found at {backend_main}")
        return False
    
    return True


def run_phase_3():
    """Run Phase 3: AI-Native Integration (same as Phase 2 since it's integrated)"""
    print("Starting Phase 3: AI-Native Integration with LangGraph")
    print("Note: Phase 3 is integrated into the backend server (Phase 2)")
    backend_main = Path(__file__).parent / "backend" / "main.py"
    
    if backend_main.exists():
        # Run the backend server which includes AI functionality
        subprocess.run([sys.executable, "-m", "uvicorn", "backend.app.main:app", "--reload", "--port", "8000"])
    else:
        print(f"Error: Phase 3 backend application not found at {backend_main}")
        return False
    
    return True


def run_all_phases():
    """Run all phases together (backend server which includes all functionality)"""
    print("Starting Full Application: All Phases Integrated")
    print("- Phase 1: In-Memory CLI functionality available via API")
    print("- Phase 2: Full-Stack with FastAPI and Neon DB")
    print("- Phase 3: AI-Native Integration with LangGraph and Urdu/English support")
    
    backend_main = Path(__file__).parent / "backend" / "main.py"
    
    if backend_main.exists():
        # Run the backend server which includes all functionality
        subprocess.run([sys.executable, "-m", "uvicorn", "backend.app.main:app", "--reload", "--port", "8000"])
    else:
        print(f"Error: Backend application not found at {backend_main}")
        return False
    
    return True


def main():
    parser = argparse.ArgumentParser(description='Todo Application - Hackathon II')
    parser.add_argument('phase', nargs='?', default='all', 
                        choices=['1', '2', '3', 'all'],
                        help='Run specific phase: 1 (CLI), 2 (Backend), 3 (AI), all (default)')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("TODO APPLICATION - HACKATHON II")
    print("Phased Implementation:")
    print("- Phase 1: In-Memory CLI Todo with Python 3.13")
    print("- Phase 2: Full-Stack Evolution with FastAPI, Next.js, and Neon DB") 
    print("- Phase 3: AI-Native Integration using LangGraph and Urdu/English support")
    print("=" * 60)
    
    if args.phase == '1':
        success = run_phase_1()
    elif args.phase == '2':
        success = run_phase_2()
    elif args.phase == '3':
        success = run_phase_3()
    elif args.phase == 'all':
        success = run_all_phases()
    else:
        print(f"Unknown phase: {args.phase}")
        return 1
    
    if not success:
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())