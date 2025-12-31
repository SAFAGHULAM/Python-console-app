# CLI Interface Contract: Todo In-Memory Python Console Application

## Overview
This document defines the command-line interface contract for the todo application, specifying the available operations and their expected inputs and outputs.

## Operations

### 1. Add Todo
**Command**: User selects option 1 from main menu
**Input**:
- Title (required, string)
- Description (optional, string)
**Output**:
- Success: Confirmation message with assigned ID
- Error: Error message if title is empty

### 2. View Todos
**Command**: User selects option 2 from main menu
**Input**: None
**Output**:
- List of all todos with ID, title, description, and completion status
- Message if no todos exist

### 3. Update Todo
**Command**: User selects option 3 from main menu
**Input**:
- Todo ID (required, integer)
- New title (optional, string)
- New description (optional, string)
**Output**:
- Success: Confirmation message
- Error: Error message if ID doesn't exist or invalid input

### 4. Delete Todo
**Command**: User selects option 4 from main menu
**Input**:
- Todo ID (required, integer)
**Output**:
- Success: Confirmation message
- Error: Error message if ID doesn't exist

### 5. Mark Todo Complete/Incomplete
**Command**: User selects option 5 from main menu
**Input**:
- Todo ID (required, integer)
- Status (required, boolean - complete/incomplete)
**Output**:
- Success: Confirmation message
- Error: Error message if ID doesn't exist

### 6. Exit Application
**Command**: User selects option 6 from main menu
**Input**: None
**Output**:
- Application terminates gracefully

## Error Handling
- Invalid menu selections return error message and return to main menu
- Invalid IDs return error message and return to main menu
- Empty titles return error message and return to relevant operation
- Invalid input types return error message and return to relevant operation

## Validation Rules
- Todo title must not be empty
- Todo ID must exist in current session
- User input must match expected data types
- Menu selections must be within valid range