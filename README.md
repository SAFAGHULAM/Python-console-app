# Python Console Application

A simple in-memory todo console application built with Python, following spec-driven development principles.

## Features

- Add todos with title and description
- View all todos with unique IDs and completion status
- Update existing todo title and/or description
- Delete todos by ID
- Mark todos as complete or incomplete
- All data stored in memory only (no persistence)

## Requirements

- Python 3.13+
- UV package manager (optional, for dependency management)

## Setup

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies (if using UV):
   ```bash
   uv sync
   ```
   Or if using pip:
   ```bash
   pip install -e .
   ```

## Usage

Run the application:
```bash
python src/main.py
```

Or if installed as a package:
```bash
todo-app
```

The application provides a menu-driven interface for all operations.

## Project Structure

```
src/
├── main.py                 # Application entry point
├── todo_app/               # Main application package
│   ├── __init__.py
│   ├── models/             # Data models
│   │   └── todo.py         # Todo data model
│   ├── services/           # Business logic
│   │   └── todo_service.py # Todo service
│   ├── cli/                # Command-line interface
│   │   └── main.py         # CLI interface
│   └── utils/              # Utility functions
│       └── input_validator.py # Input validation utilities
```

## Development

This project follows spec-driven development using Claude Code and Spec-Kit Plus. All implementation follows the approved specifications in the `specs/` directory.

## Architecture

- **Models**: Define data structures (Todo class)
- **Services**: Handle business logic (TodoService)
- **CLI**: Handle user interface (TodoCLI)
- **Utils**: Provide helper functions (input validation)

## Compliance

This implementation complies with the project constitution:
- Spec-driven development
- Simplicity over complexity
- In-memory data integrity
- Clean code standards
- Deterministic behavior
- CLI usability"# Python-console-app" 
