# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "System shall accept non-empty string input for todo title.",
      "System shall create a new todo item with \"incomplete\" status by default.",
      "System shall add the new todo to the internal collection.",
      "System shall provide confirmation message upon successful creation.",
      "System shall reject empty or whitespace-only titles.",
      "System shall display all todos in indexed list format.",
      "System shall show completion status using visual indicators (\u2713 for done, \u25cb for pending).",
      "System shall display \"No todos found!\" when list is empty.",
      "System shall show index numbers for each todo item.",
      "System shall display current todos before allowing selection.",
      "System shall accept valid index input for todo selection.",
      "System shall toggle completion status (done \u2194 pending).",
      "System shall provide confirmation message after status change.",
      "System shall validate index bounds and reject invalid indices.",
      "System shall handle empty todo list gracefully.",
      "System shall accept valid index input for todo removal.",
      "System shall permanently remove selected todo from collection.",
      "System shall provide confirmation message after removal.",
      "System shall display numbered menu options (1-5).",
      "System shall show current todo count in menu.",
      "System shall accept valid menu selections (1-5).",
      "System shall execute corresponding feature based on selection.",
      "System shall handle invalid menu selections with error messages.",
      "System shall provide exit option (option 5).",
      "System shall handle keyboard interrupt (Ctrl+C) gracefully."
    ],
    "non_functional_requirements": [
      "Application shall respond to user input within 1 second.",
      "Memory usage shall not exceed 50MB during normal operation.",
      "Application startup time shall be under 3 seconds.",
      "Menu options shall be clearly labeled and numbered.",
      "Error messages shall be descriptive and user-friendly.",
      "Visual status indicators shall be intuitive (\u2713 for complete, \u25cb for incomplete).",
      "Application shall provide clear confirmation messages for all actions.",
      "Application shall handle invalid input without crashing.",
      "Application shall gracefully handle keyboard interrupts.",
      "Application shall validate all user inputs before processing.",
      "Code shall follow object-oriented design principles.",
      "Classes shall have single responsibility.",
      "Methods shall be well-documented with clear interfaces."
    ],
    "constraints": [
      "Console-based application only.",
      "Single-user system (no multi-user support).",
      "No persistent storage (data lost on application exit).",
      "No network connectivity required."
    ],
    "uml_entities": [
      {
        "name": "Todo",
        "attributes": [
          "title: String",
          "done: Boolean"
        ],
        "methods": [
          "__init__(title)",
          "toggle()",
          "isDone()",
          "getTitle()",
          "__str__()"
        ]
      },
      {
        "name": "TodoManager",
        "attributes": [
          "todos: List<Todo>"
        ],
        "methods": [
          "__init__()",
          "addTodo(title)",
          "removeTodo(index)",
          "toggleTodo(index)",
          "getAllTodos()",
          "getPendingTodos()",
          "getTodoCount()"
        ]
      },
      {
        "name": "TodoApp",
        "attributes": [
          "manager: TodoManager"
        ],
        "methods": [
          "__init__()",
          "start()",
          "showMenu()",
          "getInput(prompt)",
          "getIntInput(prompt)",
          "displayTodos()",
          "handleUserChoice(choice)"
        ]
      }
    ],
    "relationships": [
      {
        "from": "TodoApp",
        "to": "TodoManager",
        "type": "composition",
        "label": "manages"
      },
      {
        "from": "TodoManager",
        "to": "Todo",
        "type": "composition",
        "label": "contains"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "TodoApp",
          "type": "control"
        },
        {
          "name": "TodoManager",
          "type": "control"
        },
        {
          "name": "Todo",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "TodoApp",
          "message": "start application"
        },
        {
          "order": 2,
          "from": "TodoApp",
          "to": "TodoApp",
          "message": "displayMenu()"
        },
        {
          "order": 3,
          "from": "TodoApp",
          "to": "User",
          "message": "display menu options, prompt for choice"
        },
        {
          "order": 4,
          "from": "User",
          "to": "TodoApp",
          "message": "enterChoice(\"1\") (Add Todo)"
        },
        {
          "order": 5,
          "from": "TodoApp",
          "to": "TodoApp",
          "message": "getInput(\"Enter todo title:\")"
        },
        {
          "order": 6,
          "from": "User",
          "to": "TodoApp",
          "message": "enterTitle(\"Buy groceries\")"
        },
        {
          "order": 7,
          "from": "TodoApp",
          "to": "TodoManager",
          "message": "addTodo(\"Buy groceries\")"
        },
        {
          "order": 8,
          "from": "TodoManager",
          "to": "Todo",
          "message": "create(title=\"Buy groceries\", status=\"incomplete\")"
        },
        {
          "order": 9,
          "from": "TodoManager",
          "to": "TodoApp",
          "message": "confirmation of add"
        },
        {
          "order": 10,
          "from": "TodoApp",
          "to": "User",
          "message": "\"Todo added successfully!\""
        },
        {
          "order": 11,
          "from": "TodoApp",
          "to": "TodoApp",
          "message": "displayMenu()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Simple Todo List Application",
        "use_cases": [
          {
            "name": "Add Todo Item",
            "alias": "UC1"
          },
          {
            "name": "View All Todos",
            "alias": "UC2"
          },
          {
            "name": "Toggle Todo Status",
            "alias": "UC3"
          },
          {
            "name": "Remove Todo Item",
            "alias": "UC4"
          },
          {
            "name": "Navigate Menu",
            "alias": "UC5"
          },
          {
            "name": "Exit Application",
            "alias": "UC6"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        },
        {
          "from": "A1",
          "to": "UC6"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-daf665f3/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-daf665f3/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
