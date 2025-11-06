import flet as ft
from components.Task import Task


class TodoApp(ft.Column):
    def __init__(self):
        super().__init__()
        self.new_task = ft.TextField(hint_text="Add a new task.", expand=True)
        self.tasks_left = ft.Text("0 tasks left.")
        self.tasks_done = ft.Text("")

        self.width = 600
        self.tasks = ft.Column()
        self.filter = ft.Tabs(
            selected_index=0,
            on_change=self.tabs_changed,
            tabs=[
                ft.Tab(text="All"),
                ft.Tab(text="Active"),
                ft.Tab(text="Completed"),
            ],
        )

        # Rows for status text
        self.tasks_left_row = ft.Row(
            alignment=ft.MainAxisAlignment.END,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[self.tasks_left],
        )
        self.tasks_done_row = ft.Row(
            alignment=ft.MainAxisAlignment.END,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[],
        )

        # Footer column to hold either tasks_left_row or tasks_done_row
        self.footer = ft.Column(controls=[self.tasks_left_row])

        self.controls = [
            ft.Row(
                [
                    ft.Text(
                        "To-Do App",
                        style=ft.TextStyle(
                            size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_500
                        ),
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            ft.Row(
                controls=[
                    self.new_task,
                    ft.FloatingActionButton(
                        icon=ft.Icons.ADD, on_click=self.add_clicked
                    ),
                ],
            ),
            ft.Column(
                spacing=20,
                controls=[
                    self.filter,
                    self.tasks,
                    self.footer,
                ],
            ),
        ]

    def before_update(self):
        status = self.filter.tabs[self.filter.selected_index].text

        # Count pending and completed
        pending = sum(1 for t in self.tasks.controls if not t.completed)
        completed = len(self.tasks.controls) - pending

        # Update visibility
        for task in self.tasks.controls:
            if status == "All":
                task.visible = True
            elif status == "Active":
                task.visible = not task.completed
            elif status == "Completed":
                task.visible = task.completed

        # Update text
        self.tasks_left.value = f"{pending} task{'s' if pending != 1 else ''} left."
        self.tasks_done.value = f"{completed} task{'s' if completed != 1 else ''} done."

        # Update footer
        if status == "Completed":
            self.footer.controls = [self.tasks_done_row]
            self.tasks_done_row.controls = [self.tasks_done]
            self.tasks_left_row.controls = []
        else:
            self.footer.controls = [self.tasks_left_row]
            self.tasks_left_row.controls = [self.tasks_left]
            self.tasks_done_row.controls = []

    def add_clicked(self, e):
        if not self.new_task.value.strip():
            return
        task = Task(
            self.new_task.value.strip(), self.task_delete, self.task_status_changed
        )
        self.tasks.controls.append(task)
        self.new_task.value = ""
        self.update()

    def task_delete(self, task):
        self.tasks.controls.remove(task)
        self.update()

    def tabs_changed(self, e):
        self.update()

    def task_status_changed(self):
        self.update()
