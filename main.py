class Todo:
    def __init__(self, title: str="", done: bool=False):
        self.title = title
        self.done = done
    def __init__(self, title: str):
        if not title or title.strip() == "":
            raise ValueError("Todo title cannot be empty.")
        self.title = title.strip()
        self.done = False
    def toggle(self) -> None:
        self.done = not self.done
    def isDone(self) -> bool:
        return self.done
    def getTitle(self) -> str:
        return self.title
    def __str__(self) -> str:
        status_char = '\u2713' if self.done else '\u25cb'
        return f"{status_char} {self.title}"

class TodoApp:
    def __init__(self, manager: TodoManager=None, todomanager : manages=None):
        self.manager = manager
        self.todomanager : manages = todomanager : manages
    def __init__(self):
        self.manager = TodoManager()
    def start(self) -> None:
        while True:
            try:
                self.showMenu()
                choice = self.getInput("Enter your choice: ")
                if not self.handleUserChoice(choice):
                    break
            except KeyboardInterrupt:
                print("\nExiting application. Goodbye!")
                break
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
    def showMenu(self) -> None:
        self.displayTodos()
        print("\n--- Todo App Menu ---")
        print(f"Current Todos: {self.manager.getTodoCount()}")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Toggle Todo Status")
        print("4. Remove Todo")
        print("5. Exit")
        print("---------------------")
    def getInput(self, prompt: str) -> str:
        return input(prompt).strip()
    def getIntInput(self, prompt: str) -> int:
        while True:
            try:
                value = self.getInput(prompt)
                if not value:
                    raise ValueError("Input cannot be empty.")
                return int(value)
            except ValueError:
                print("Invalid input. Please enter a number.")
    def displayTodos(self) -> None:
        todos = self.manager.getAllTodos()
        print("\n--- Your Todos ---")
        if not todos:
            print("No todos found!")
            return
        for i, todo in enumerate(todos):
            print(f"{i+1}. {todo}")
        print("------------------")
    def handleUserChoice(self, choice: str) -> bool:
        if choice == '1':
            title = self.getInput("Enter todo title: ")
            if title:
                self.manager.addTodo(title)
                print("Todo added successfully!")
            else:
                print("Todo title cannot be empty.")
        elif choice == '2':
            self.displayTodos()
        elif choice == '3':
            self.displayTodos()
            if not self.manager.getAllTodos(): return True
            try:
                index = self.getIntInput("Enter the number of the todo to toggle: ") - 1
                self.manager.toggleTodo(index)
                print("Todo status toggled successfully!")
            except IndexError:
                print("Invalid todo number.")
        elif choice == '4':
            self.displayTodos()
            if not self.manager.getAllTodos(): return True
            try:
                index = self.getIntInput("Enter the number of the todo to remove: ") - 1
                self.manager.removeTodo(index)
                print("Todo removed successfully!")
            except IndexError:
                print("Invalid todo number.")
        elif choice == '5':
            print("Exiting application. Goodbye!")
            return False
        else:
            print("Invalid choice. Please try again.")
        return True

class TodoManager:
    def __init__(self, todos: List[Todo]=None, todo : contains=None):
        self.todos = todos
        self.todo : contains = todo : contains
    def __init__(self):
        self.todos = []
    def addTodo(self, title: str) -> None:
        try:
            new_todo = Todo(title)
            self.todos.append(new_todo)
        except ValueError as e:
            print(f"Error adding todo: {e}")
    def removeTodo(self, index: int) -> None:
        if not (0 <= index < len(self.todos)):
            raise IndexError("Invalid todo index.")
        del self.todos[index]
    def toggleTodo(self, index: int) -> None:
        if not (0 <= index < len(self.todos)):
            raise IndexError("Invalid todo index.")
        self.todos[index].toggle()
    def getAllTodos(self) -> List[Todo]:
        return self.todos
    def getPendingTodos(self) -> List[Todo]:
        return [todo for todo in self.todos if not todo.isDone()]
    def getTodoCount(self) -> int:
        return len(self.todos)

if __name__ == "__main__":
    todo_manager = TodoManager()
    try:
        todo_app = TodoApp(todo_manager)
    except TypeError:
        todo_app = TodoApp()
    if hasattr(todo_app, 'manager') and getattr(todo_app, 'manager', None) is None:
        setattr(todo_app, 'manager', todo_manager)
    if hasattr(todo_app, 'start') and callable(getattr(todo_app, 'start')):
        todo_app.start()

