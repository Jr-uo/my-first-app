from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button


class MyApp(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        label = Label(
            text="Hello, Android!",
            font_size=30
        )

        button = Button(
            text="Click me!",
            font_size=20
        )

        button.bind(
            on_press=lambda x: setattr(
                label, "text", "My first Android app!"
            )
        )

        layout.add_widget(label)
        layout.add_widget(button)

        return layout


MyApp().run()
