# Console-Based To-Do List Application

A persistent command-line To-Do List manager built in Python for **Elevate Labs Python Developer Internship – Task 2**.

## Features
- **View Tasks:** Displays all saved tasks with numbered indexing.
- **Add Tasks:** Appends new tasks and immediately persists them to `tasks.txt`.
- **Remove Tasks:** Deletes tasks by index with input validation and updates `tasks.txt`.
- **Persistent Storage:** Automatically loads previous tasks on startup using file handling.

## Project Structure
```text
├── todo.py        # Main CLI application script
├── tasks.txt      # Text file storing tasks persistently
└── README.md      # Project documentation