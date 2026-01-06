# Data Model: Persistent Todo Storage

## Task Entity

**Description**: Represents a single todo item with properties including description, completion status, and creation date.

**Fields**:
- `id` (string/UUID): Unique identifier for the task
- `description` (string): The text content of the task
- `completed` (boolean): Whether the task has been completed
- `created_at` (string, ISO 8601): Timestamp when the task was created
- `updated_at` (string, ISO 8601): Timestamp when the task was last modified

**Validation Rules**:
- `id` must be unique within the storage
- `description` must not be empty or null
- `completed` must be a boolean value
- `created_at` must be a valid ISO 8601 timestamp
- `updated_at` must be a valid ISO 8601 timestamp

**State Transitions**:
- `incomplete` → `completed`: When task is marked as done
- `completed` → `incomplete`: When task is marked as not done

## Storage File Structure

**Description**: A single JSON file containing an array of Task objects.

**Structure**:
```json
{
  "version": "1.0",
  "tasks": [
    {
      "id": "unique-identifier",
      "description": "Task description",
      "completed": false,
      "created_at": "2026-01-06T10:00:00Z",
      "updated_at": "2026-01-06T10:00:00Z"
    }
  ]
}
```

**Validation Rules**:
- File must contain a valid JSON object
- `version` field must exist and be a string
- `tasks` field must be an array of Task objects
- Each task in the array must conform to the Task entity structure