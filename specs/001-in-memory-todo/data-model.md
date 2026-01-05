# Data Model: In-Memory Todo Console App

## Task Entity

### Fields
- **id**: int (required, unique, auto-generated)
  - Purpose: Unique identifier for each task
  - Constraints: Positive integer, unique within the application runtime
  - Validation: Must be a positive integer

- **title**: str (required)
  - Purpose: The main description of the task
  - Constraints: Non-empty string
  - Validation: Must not be empty or only whitespace

- **description**: str (optional)
  - Purpose: Additional details about the task
  - Constraints: Can be empty
  - Validation: If present, must be a valid string

- **completed**: bool (required)
  - Purpose: Status of the task completion
  - Constraints: Boolean value (True/False)
  - Validation: Must be a boolean value

### State Transitions
- **Incomplete → Complete**: When user marks task as complete
- **Complete → Incomplete**: When user marks task as incomplete

### Validation Rules
1. Every task must have a unique ID (enforced by auto-generation)
2. Title must not be empty or only whitespace
3. ID must be a positive integer
4. Completed status must be a boolean value

## TaskList Entity

### Fields
- **tasks**: List[Task] (required)
  - Purpose: Collection of all tasks in the system
  - Constraints: Contains only valid Task entities
  - Validation: Each item must be a valid Task entity

### Operations
- **Add Task**: Add a new task to the list
- **Get All Tasks**: Retrieve all tasks in the list
- **Get Task by ID**: Retrieve a specific task by its ID
- **Update Task**: Modify an existing task's properties
- **Delete Task**: Remove a task from the list
- **Mark Complete**: Update a task's completion status to True
- **Mark Incomplete**: Update a task's completion status to False

### Validation Rules
1. Task IDs must remain unique within the list
2. Operations on non-existent tasks must return appropriate errors
3. The list must maintain consistency during all operations