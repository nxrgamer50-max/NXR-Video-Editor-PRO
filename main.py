
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

class NXRVideoEditor(App):

    def build(self):
        Window.clearcolor = (0.06, 0.06, 0.10, 1)

        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=12
        )

        title = Label(
            text="[b]NXR VIDEO EDITOR PRO[/b]",
            markup=True,
            font_size=25,
            size_hint_y=0.15
        )
        layout.add_widget(title)

        self.status = Label(
            text="Welcome to NXR Video Editor",
            size_hint_y=0.12
        )
        layout.add_widget(self.status)

        self.text = TextInput(
            hint_text="Enter video text",
            size_hint_y=0.12,
            multiline=False
        )
        layout.add_widget(self.text)

        buttons = [
            "Import Video",
            "Add Music",
            "Trim Video",
            "Slow Motion",
            "Add Text",
            "Export Video"
        ]

        for name in buttons:
            btn = Button(
                text=name,
                size_hint_y=0.12,
                background_normal="",
                background_color=(0.30, 0.18, 0.75, 1)
            )
            btn.bind(on_release=self.action)
            layout.add_widget(btn)

        return layout

    def action(self, button):
        self.status.text = button.text + " - Coming Soon"

NXRVideoEditor().run()
