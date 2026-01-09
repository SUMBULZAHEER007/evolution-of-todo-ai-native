#!/usr/bin/env python3
"""
Simple test script to verify the Todo CLI application functionality.
"""

import subprocess
import sys
import os

def test_application():
    """Test the basic functionality of the todo application."""
    print("Testing Todo CLI Application...")

    # Test that the application starts without errors
    try:
        result = subprocess.run(
            [sys.executable, "src/main.py"],
            timeout=5,  # 5 second timeout
            input="\n6",  # Send Enter then 6 to exit immediately
            text=True,
            capture_output=True,
            cwd=os.getcwd()
        )

        # Check that the application ran without errors
        if result.returncode == 0:
            print("[PASS] Application started successfully")
        else:
            print(f"[FAIL] Application failed to start. Error: {result.stderr}")
            return False

    except subprocess.TimeoutExpired:
        print("[FAIL] Application test timed out")
        return False
    except Exception as e:
        print(f"[FAIL] Error running application: {e}")
        return False

    # Verify that all required files exist
    required_files = [
        "src/main.py",
        "src/todo_manager.py",
        "src/models/todo.py"
    ]

    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"[PASS] {file_path} exists")
        else:
            print(f"[FAIL] {file_path} missing")
            return False

    print("\nAll tests passed! [SUCCESS]")
    return True

if __name__ == "__main__":
    success = test_application()
    if not success:
        sys.exit(1)