# Quickstart Guide: Todo In-Memory Python Console Application

## Prerequisites
- Python 3.13+
- UV package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `uv sync` (or `pip install -r requirements.txt` if using pip)
4. Run the application: `python -m src.main` or `python src/main.py`

## Usage
1. Run the application to start the interactive menu
2. Select options from the menu by entering the corresponding number:
   - Option 1: Add a new todo
   - Option 2: View all todos
   - Option 3: Update a todo
   - Option 4: Delete a todo
   - Option 5: Mark todo as complete/incomplete
   - Option 6: Exit the application

## Example Workflow
1. Add a todo with title "Buy groceries" and description "Milk, bread, eggs"
2. View all todos to see the newly added item with its ID
3. Mark the todo as complete when finished
4. Update the description if needed
5. Delete the todo when no longer needed

## Development
- All source code is located in the `/src` directory
- The main application entry point is in `src/main.py`
- Business logic is in `src/services/todo_service.py`
- Data models are in `src/models/todo.py`
- CLI interface is in `src/cli/main.py`

## Troubleshooting
- If the application crashes, restart it - all data is stored in memory only
- If menu options don't work, ensure you're entering valid numbers
- If a todo ID doesn't exist, verify the ID by viewing all todos first