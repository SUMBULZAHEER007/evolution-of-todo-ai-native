# Quickstart: Persistent Todo Storage

## Overview
This guide explains how to set up and run the persistent todo application with file-based storage.

## Prerequisites
- Python 3.11 or higher
- pip package manager

## Setup
1. Clone or navigate to the project directory
2. Ensure you have the required Python version installed
3. No additional dependencies needed beyond Python standard library

## Running the Application
```bash
cd src/cli
python main.py
```

## How Persistence Works
1. On startup, the application attempts to load tasks from the storage file
2. If no storage file exists, the application starts with an empty task list
3. After each task operation (add, update, delete, toggle), changes are immediately saved to the storage file
4. The storage file is located in the user's home directory as `.todo_app.json`

## Storage File Location
- Windows: `C:\Users\<username>\.todo_app.json`
- macOS/Linux: `/Users/<username>/.todo_app.json` or `/home/<username>/.todo_app.json`

## Error Handling
- If the storage file is corrupted, the application will start with an empty task list
- If the application cannot write to the storage file, operations will continue in memory but won't persist