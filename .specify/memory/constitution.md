<!--
Sync Impact Report:
Version change: N/A → 1.0.0
List of modified principles:
- Added: Spec-Driven Development
- Added: Simplicity over Complexity
- Added: In-Memory Data Integrity
- Added: Clean Code Standards
- Added: Deterministic Behavior
- Added: CLI Usability
Added sections: Project Constraints, Development Workflow
Removed sections: None
Templates requiring updates: N/A
Follow-up TODOs: None
-->

# Python Console Application Constitution

## Core Principles

### I. Spec-Driven Development
All implementation must strictly follow approved specifications; No feature implementation without an approved spec; Every change must be traceable to requirements in specs_history
<!-- Rationale: Ensures systematic development aligned with project objectives and prevents scope creep -->

### II. Simplicity over Complexity
Design must suit beginner to intermediate Python learners; Start simple, follow YAGNI principles; No overengineering beyond Phase I requirements
<!-- Rationale: Maintains accessibility for learning purposes and prevents unnecessary complexity -->

### III. In-Memory Data Integrity
Tasks exist only during runtime with no persistence layer; Data integrity maintained during single session; No file system persistence, databases, or serialization
<!-- Rationale: Aligns with Phase I requirements for in-memory storage only -->

### IV. Clean Code Standards
Readable, modular, and maintainable Python code; Code must follow PEP 8 style guidelines; All code must be testable and properly structured
<!-- Rationale: Ensures maintainable and educational codebase for learners -->

### V. Deterministic Behavior
Each command produces predictable and testable results; Applications runs without crashes or unhandled exceptions; All features function correctly in a single session
<!-- Rationale: Ensures reliable user experience and testable behavior -->

### VI. CLI Usability
Clear prompts, consistent formatting, and user-friendly feedback; Single entry point for application execution; All interaction through command-line interface
<!-- Rationale: Provides accessible interface appropriate for console application -->

## Project Constraints
- No external libraries unless explicitly required by spec
- No GUI, web, or API components
- No background services or async processing
- Scope limited strictly to Phase I features (Add, View, Update, Delete, Mark Complete/Incomplete)
- UV package manager required for environment management
- Code must follow PEP 8 style guidelines
- /src directory must contain all Python source code
- specs_history/ must contain all specification iterations

## Development Workflow
- All requirements are traceable to specifications in specs_history
- Repository structure matches defined deliverables
- Each todo must have a unique ID, title, description, and completion status
- Must implement all 5 basic features: Add, View, Update, Delete, Mark Complete/Incomplete
- Codebase passes basic linting and readability review
- Project meets Phase I objectives with no overengineering

## Governance

Constitution supersedes all other practices; All implementation must comply with these principles; Amendments require documentation and approval; All PRs/reviews must verify compliance with spec-driven development and Phase I constraints; Use CLAUDE.md for runtime development guidance

**Version**: 1.0.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31
