# Persistence Contract: Persistent Todo Storage

## Overview
This contract defines the interface and behavior for the persistence layer in the todo application.

## Interface: PersistenceService

### Methods

#### `load_tasks() -> List[Task]`
- **Purpose**: Load all tasks from persistent storage
- **Returns**: List of Task objects from storage
- **Behavior**: 
  - If storage file exists and is valid, returns all tasks
  - If storage file doesn't exist, returns empty list
  - If storage file is corrupted, returns empty list and logs error
- **Error handling**: Returns empty list if file is inaccessible or corrupted

#### `save_tasks(tasks: List[Task]) -> bool`
- **Purpose**: Save all tasks to persistent storage
- **Parameters**: List of Task objects to persist
- **Returns**: Boolean indicating success of save operation
- **Behavior**: 
  - Writes all tasks to storage file in JSON format
  - Overwrites existing content
  - Creates file if it doesn't exist
- **Error handling**: Returns false if write operation fails

#### `get_storage_path() -> str`
- **Purpose**: Get the path to the storage file
- **Returns**: String path to the storage file
- **Behavior**: Returns consistent path across application runs

## Data Contract: Task Serialization

### Format
Tasks are serialized to JSON with the following structure:
```json
{
  "id": "string",
  "description": "string",
  "completed": "boolean",
  "created_at": "ISO 8601 timestamp string",
  "updated_at": "ISO 8601 timestamp string"
}
```

### Validation
- All fields are required
- `id` must be unique within the storage
- `description` must not be empty
- `completed` must be a boolean
- Timestamps must be valid ISO 8601 format

## Error Handling Contract

### File Access Errors
- If storage file cannot be read, return empty task list
- If storage file cannot be written, return appropriate error status
- Log all file access errors for debugging

### Data Validation Errors
- If stored data doesn't match expected format, return empty task list
- Log validation errors for debugging
- Never crash the application due to storage errors