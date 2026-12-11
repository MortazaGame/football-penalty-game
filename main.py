
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Line, Ellipse
from kivy.core.window import Window
from kivy.clock import Clock
import random

class FootballField(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.ball_x = 0.5
        self.ball_y = 0.18
        self.target = None
        self.bind(pos=self.draw, size=self.draw)
        self.draw()

    def draw(self, *args):
        self.canvas.clear()
        with self.canvas:
            Color(0.08, 0.48, 0.16, 1)
            Rectangle(pos=self.pos, size=self.size)

            Color(1, 1, 1, 1)
            Line(rectangle=(self.x + self.width*.1,
                            self.y + self.height*.35,
                            self.width*.8, self.height*.6), width=2)

            # Goal
            Line(rectangle=(self.x+self.width*.28,
                            self.y+self.height*.69,
                            self.width*.44,
                            self.height*.22), width=4)

            # Goal net
            for i in range(1, 7):
                xx = self.x+self.width*(.28+i*.44/7)
                Line(points=[xx, self.y+self.height*.69,
                             xx, self.y+self.height*.91], width=1)

            # Goalkeeper
            Color(0.1, 0.3, 1, 1)
            Rectangle(pos=(self.x+self.width*.43,
                           self.y+self.height*.66),
                      size=(self.width*.14, self.height*.07))

            # Ball
            Color(1, 1, 1, 1)
            Ellipse(pos=(self.x+self.width*self.ball_x-self.width*.025,
                         self.y+self.height*self.ball_y-self.height*.025),
                    size=(self.width*.05, self.height*.05))

class PenaltyGame(App):
    def build(self):
        self.score = 0
        self.shots = 0

        root = BoxLayout(orientation="vertical", padding=8, spacing=8)

        self.info = Label(
            text="PENALTY FOOTBALL",
            font_size="25sp",
            size_hint_y=.12
        )
        root.add_widget(self.info)

        self.field = FootballField(size_hint_y=.68)
        root.add_widget(self.field)

        self.message = Label(
            text="جهت شوت را انتخاب کن!",
            font_size="18sp",
            size_hint_y=.1
        )
        root.add_widget(self.message)

        buttons = BoxLayout(size_hint_y=.15, spacing=8)

        for direction in ["چپ", "وسط", "راست"]:
            btn = Button(text=direction, font_size="20sp")
            btn.bind(on_release=lambda b, d=direction: self.shoot(d))
            buttons.add_widget(btn)

        root.add_widget(buttons)
        return root

    def shoot(self, direction):
        if self.shots >= 10:
            self.message.text = "بازی تمام شد! دوباره شروع کن."
            self.info.text = f"امتیاز نهایی: {self.score} از ۱۰"
            return

        goalkeeper = random.choice(["چپ", "وسط", "راست"])
        self.shots += 1

        positions = {"چپ": .36, "وسط": .5, "راست": .64}
        self.field.ball_x = positions[direction]
        self.field.ball_y = .55
        self.field.draw()

        if direction != goalkeeper:
            self.score += 1
            self.message.text = "⚽ گل شد!"
        else:
            self.message.text = "🧤 دروازه‌بان توپ را گرفت!"

        self.info.text = f"گل: {self.score}    شوت: {self.shots}/10"

        if self.shots == 10:
            Clock.schedule_once(self.finish, 1)

    def finish(self, dt):
        self.info.text = f"پایان بازی! امتیاز: {self.score}/10"
        self.message.text = "برای بازی دوباره، برنامه را اجرا کن."

if __name__ == "__main__":
    PenaltyGame().run()
