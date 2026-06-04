from edifice import App, Label, Window, component, Button, TextInput, HBoxView, VBoxView, use_state

@component
def MainComponent(self):
    text, set_text = use_state("")
    todos, set_todos = use_state([])

    def add_todo():
        set_todos([*todos, text])
        set_text("")

    with Window(title="Todo List"):
        with HBoxView(style={"padding": 10}):
            TextInput(text=text, on_change=set_text, style={"padding": 2, "width": 120})
            Button("Add", on_click=lambda _: add_todo())

        with VBoxView(style={"padding": 10}):
            for todo in todos:
                Label(todo)


def main():
    App(MainComponent()).start()


if __name__ == "__main__":
    main()