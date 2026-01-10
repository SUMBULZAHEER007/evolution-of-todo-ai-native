from flask import Flask, request, jsonify
import os

# Initialize Flask app
app = Flask(__name__)

# In-memory storage for todos
todos = []

# Counter for generating unique IDs
todo_id_counter = 1


@app.route('/')
def home():
    """Root route that returns a simple text response."""
    return "Todo AI Backend Running"


@app.route('/add', methods=['POST'])
def add_todo():
    """Add a new todo item to the in-memory storage."""
    global todo_id_counter
    
    # Get JSON data from request
    data = request.get_json()
    
    # Validate that 'task' field exists in the request
    if not data or 'task' not in data:
        return jsonify({'error': 'Missing task field'}), 400
    
    task_text = data['task']
    
    # Create a new todo item
    new_todo = {
        'id': todo_id_counter,
        'task': task_text,
        'completed': False
    }
    
    # Add to the todos list
    todos.append(new_todo)
    
    # Increment the ID counter
    todo_id_counter += 1
    
    # Return the newly created todo
    return jsonify(new_todo), 201


@app.route('/todos', methods=['GET'])
def get_todos():
    """Return all stored todos as JSON."""
    return jsonify(todos)


if __name__ == '__main__':
    # Get the port from environment variable, default to 8000
    port = int(os.environ.get('PORT', 8000))
    
    # Bind to 0.0.0.0 to be accessible externally
    app.run(host='0.0.0.0', port=port, debug=False)