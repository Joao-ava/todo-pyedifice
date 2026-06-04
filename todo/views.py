from typing import Callable
from edifice import Label, Window, component, Button, TextInput, HBoxView, VBoxView, use_state, CheckBox
from PySide6 import QtCore
from todo.entities import Todo


@component
def TodoItem(self, todo: Todo, toggle_todo: Callable[[int], None], remove_todo: Callable[[int], None]):
    with HBoxView():
        CheckBox(checked=todo.completed, on_change=lambda _: toggle_todo(todo.id))
        Label(todo.title, style={"text-decoration": "line-through" if todo.completed else "none"})
        Button("Remove", on_click=lambda _: remove_todo(todo.id), style={"margin-left": "auto"})


@component
def InputTodo(self, add_todo: Callable[str, None]):
    text, set_text = use_state("")

    def handle_add():
        add_todo(text)
        set_text("")

    def add_todo_by_enter(event):
        if event.key() != QtCore.Qt.Key.Key_Return:
            return
        handle_add()

    with HBoxView():
        TextInput(
            text=text,
            on_change=set_text,
            style={"padding": 2, "width": 120},
            on_key_up=add_todo_by_enter
        )
        Button("+ Add", on_click=lambda _: handle_add())


@component
def MainComponent(self):
    todos, set_todos = use_state([])
    def add_todo(title: str):
        set_todos([*todos, Todo(id=len(todos) + 1, title=title, completed=False)])

    def toggle_todo(todo_id: int):
        set_todos([Todo(id=todo.id, title=todo.title, completed=not todo.completed) if todo.id == todo_id else todo for todo in todos])

    def remove_todo(todo_id: int):
        set_todos([todo for todo in todos if todo.id != todo_id])

    with VBoxView(style={"padding": 10}):
        InputTodo(add_todo=add_todo)

        with VBoxView():
            for todo in todos:
                TodoItem(todo=todo, toggle_todo=toggle_todo, remove_todo=remove_todo)


@component
def MainWindow(self):
    with Window(title="Todo List"):
        MainComponent()
