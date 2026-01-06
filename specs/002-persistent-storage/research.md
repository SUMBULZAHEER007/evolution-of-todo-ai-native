# Research: Persistent Todo Storage

## Decision: File Format for Storage
**Rationale**: JSON was selected as the file format for storing tasks because it's human-readable, widely supported in Python via the standard library, and provides a good balance between simplicity and structure. JSON is also easily debuggable and can be manually edited if needed.
**Alternatives considered**: 
- YAML: More readable but requires external dependency (PyYAML)
- Pickle: Native Python serialization but not human-readable and potentially unsafe
- CSV: Simple but not ideal for complex nested data structures
- SQLite: More robust but violates the "no databases" constraint

## Decision: Storage Location
**Rationale**: The storage file will be created in the user's home directory as a hidden file (.todo_app.json) to ensure it persists across application runs while being in a standard location. This approach ensures the file is not accidentally deleted with the application code.
**Alternatives considered**:
- Current working directory: Could be deleted or lost if user runs app from different locations
- Application directory: Would be deleted when application is updated or reinstalled
- System temp directory: Files might be cleaned up by system periodically

## Decision: Error Handling Strategy
**Rationale**: The application will handle missing or corrupted storage files gracefully by initializing with an empty task list. This ensures the application remains functional even if persistence fails.
**Alternatives considered**:
- Crash on error: Would make the application unusable if storage fails
- Automatic backup restoration: Would add complexity beyond the scope

## Decision: Persistence Trigger Strategy
**Rationale**: Tasks will be saved to storage immediately after each operation (add, update, delete, toggle) to ensure data is never lost in case of unexpected application termination. This provides the highest level of data safety.
**Alternatives considered**:
- Periodic saves: Risk of data loss if application crashes between saves
- Batch saves: More complex logic to track changes and potential data loss
- Save on exit only: Risk of data loss if application crashes before clean exit

## Decision: Task Model Design
**Rationale**: The Task model will be extended to include serialization/deserialization methods to convert between in-memory objects and JSON representation. This maintains clean separation of concerns while enabling persistence.
**Alternatives considered**:
- Direct dictionary manipulation: Would mix data and persistence concerns
- Separate persistence models: Would add unnecessary complexity for this simple application