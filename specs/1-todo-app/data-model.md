# Data Model: Todo In-Memory Python Console Application

## Entity: Todo

**Description**: Represents a single task in the todo application

**Fields**:
- `id` (int): Unique identifier for the todo, auto-incremented
- `title` (str): Title or summary of the todo task
- `description` (str): Detailed description of the todo task (optional, can be empty)
- `completed` (bool): Status indicating if the task is completed (default: False)

**Validation rules**:
- `id` must be unique within the application session
- `title` must not be empty or None
- `completed` must be a boolean value

**State transitions**:
- `incomplete` → `completed`: When user marks todo as complete
- `completed` → `incomplete`: When user marks todo as incomplete

## Entity: TodoList

**Description**: Collection of Todo items stored in memory during runtime

**Fields**:
- `todos` (list): List of Todo objects
- `next_id` (int): Counter for generating unique IDs for new todos

**Operations**:
- Add new todo to the list
- Retrieve todos by ID
- Update todo properties
- Delete todo by ID
- Mark todo as complete/incomplete
- List all todos

**Validation rules**:
- No duplicate IDs allowed
- ID must exist when retrieving, updating, or deleting