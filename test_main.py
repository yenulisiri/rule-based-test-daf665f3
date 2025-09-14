import unittest
from unittest.mock import patch, MagicMock
from main import Todo, TodoApp, TodoManager
from typing import List

class TestTodo(unittest.TestCase):

    def test_todo_creation_with_title(self):
        todo = Todo("Buy groceries")
        self.assertEqual(todo.title, "Buy groceries")
        self.assertFalse(todo.done)

    def test_todo_creation_empty_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            Todo("")

    def test_todo_creation_whitespace_title_raises_value_error(self):
        with self.assertRaises(ValueError):
            Todo("   ")

    def test_todo_toggle(self):
        todo = Todo("Pay bills")
        todo.toggle()
        self.assertTrue(todo.done)
        todo.toggle()
        self.assertFalse(todo.done)

    def test_todo_is_done(self):
        todo = Todo("Call mom")
        self.assertFalse(todo.isDone())
        todo.toggle()
        self.assertTrue(todo.isDone())

    def test_todo_get_title(self):
        todo = Todo("Write report")
        self.assertEqual(todo.getTitle(), "Write report")

    def test_todo_str_representation_done(self):
        todo = Todo("Submit taxes")
        todo.toggle()
        self.assertEqual(str(todo), '\u2713 Submit taxes')

    def test_todo_str_representation_pending(self):
        todo = Todo("Book flight")
        self.assertEqual(str(todo), '\u25cb Book flight')

class TestTodoManager(unittest.TestCase):

    def setUp(self):
        self.manager = TodoManager()

    def test_add_todo(self):
        self.manager.addTodo("Walk the dog")
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.assertEqual(self.manager.getAllTodos()[0].title, "Walk the dog")

    def test_add_todo_empty_title_handled(self):
        self.manager.addTodo("")  # Should not raise an exception, just print an error
        self.assertEqual(self.manager.getTodoCount(), 0) # Should not add an invalid Todo

    def test_remove_todo(self):
        self.manager.addTodo("Clean room")
        self.manager.removeTodo(0)
        self.assertEqual(self.manager.getTodoCount(), 0)

    def test_remove_todo_invalid_index_raises_index_error(self):
        self.manager.addTodo("Wash car")
        with self.assertRaises(IndexError):
            self.manager.removeTodo(1)
        with self.assertRaises(IndexError):
            self.manager.removeTodo(-1)

    def test_toggle_todo(self):
        self.manager.addTodo("Do laundry")
        self.manager.toggleTodo(0)
        self.assertTrue(self.manager.getAllTodos()[0].done)

    def test_toggle_todo_invalid_index_raises_index_error(self):
        self.manager.addTodo("Mow lawn")
        with self.assertRaises(IndexError):
            self.manager.toggleTodo(1)
        with self.assertRaises(IndexError):
            self.manager.toggleTodo(-1)

    def test_get_all_todos(self):
        self.manager.addTodo("Study")
        self.manager.addTodo("Exercise")
        todos = self.manager.getAllTodos()
        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0].title, "Study")
        self.assertEqual(todos[1].title, "Exercise")

    def test_get_pending_todos(self):
        self.manager.addTodo("Read book")
        self.manager.addTodo("Cook dinner")
        self.manager.toggleTodo(0)  # Mark "Read book" as done
        pending_todos = self.manager.getPendingTodos()
        self.assertEqual(len(pending_todos), 1)
        self.assertEqual(pending_todos[0].title, "Cook dinner")

    def test_get_todo_count(self):
        self.manager.addTodo("Shop online")
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.manager.addTodo("Visit museum")
        self.assertEqual(self.manager.getTodoCount(), 2)

class TestTodoApp(unittest.TestCase):

    def setUp(self):
        self.manager = TodoManager()
        self.app = TodoApp(self.manager)

    @patch('builtins.input', return_value='5')
    @patch('main.TodoApp.showMenu')
    @patch('main.TodoApp.handleUserChoice')
    def test_start_exits_on_choice_5(self, mock_handle_user_choice, mock_show_menu, mock_input):
        mock_handle_user_choice.return_value = False
        self.app.start()
        mock_show_menu.assert_called_once()
        mock_handle_user_choice.assert_called_once_with('5')

    @patch('builtins.input', side_effect=KeyboardInterrupt)
    def test_start_handles_keyboard_interrupt(self, mock_input):
        with patch('builtins.print') as mock_print:
            self.app.start()
            mock_print.assert_called_with("\nExiting application. Goodbye!")

    @patch('builtins.input', return_value='invalid')
    def test_get_int_input_invalid_input(self, mock_input):
        with patch('builtins.print') as mock_print:
            app = TodoApp()
            app.getInput = MagicMock(return_value = "abc")
            app.getIntInput("Prompt: ")
            mock_print.assert_called_with("Invalid input. Please enter a number.")

    @patch('builtins.print')
    def test_display_todos_empty_list(self, mock_print):
        self.app.displayTodos()
        mock_print.assert_called_with("No todos found!")

    @patch('builtins.print')
    def test_display_todos_non_empty_list(self, mock_print):
        self.manager.addTodo("Test todo")
        self.app.displayTodos()
        mock_print.assert_called()
        # Assert that it printed the todo - difficult without capturing output exactly

    @patch('builtins.input', return_value='Test todo')
    def test_handle_user_choice_add_todo(self, mock_input):
        self.app.handleUserChoice('1')
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.assertEqual(self.manager.getAllTodos()[0].title, "Test todo")

    @patch('builtins.print')
    def test_handle_user_choice_view_todos(self, mock_print):
        with patch.object(self.app, 'displayTodos') as mock_display_todos:
            self.app.handleUserChoice('2')
            mock_display_todos.assert_called_once()

    @patch('builtins.input', return_value='1')
    def test_handle_user_choice_toggle_todo(self, mock_input):
        self.manager.addTodo("Toggle this")
        self.app.handleUserChoice('3')
        self.assertTrue(self.manager.getAllTodos()[0].done)

    @patch('builtins.input', return_value='1')
    def test_handle_user_choice_remove_todo(self, mock_input):
        self.manager.addTodo("Remove this")
        self.app.handleUserChoice('4')
        self.assertEqual(self.manager.getTodoCount(), 0)

    def test_handle_user_choice_exit(self):
        result = self.app.handleUserChoice('5')
        self.assertFalse(result)

    @patch('builtins.print')
    def test_handle_user_choice_invalid(self, mock_print):
        self.app.handleUserChoice('6')
        mock_print.assert_called_with("Invalid choice. Please try again.")

    @patch('builtins.input', return_value='1')
    def test_handle_user_choice_toggle_todo_invalid_index(self, mock_input):
        with patch('builtins.print') as mock_print:
            self.app.handleUserChoice('3')
            mock_print.assert_called_with("Invalid todo number.")

    @patch('builtins.input', return_value='1')
    def test_handle_user_choice_remove_todo_invalid_index(self, mock_input):
        with patch('builtins.print') as mock_print:
            self.app.handleUserChoice('4')
            mock_print.assert_called_with("Invalid todo number.")

    @patch('builtins.input', return_value='test')
    def test_getInput(self, mock_input):
        app = TodoApp()
        result = app.getInput("Enter something: ")
        self.assertEqual(result, "test")

    @patch('builtins.input', return_value='1')
    def test_getIntInput(self, mock_input):
        app = TodoApp()
        result = app.getIntInput("Enter a number: ")
        self.assertEqual(result, 1)

if __name__ == '__main__':
    unittest.main()