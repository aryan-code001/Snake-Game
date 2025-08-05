from turtle import Turtle


class Scoreboard():
    def __init__(self):
        self.scorre = Turtle()
        self.SCORE = 0
        self.scorre.color("white")
        self.scorre.penup()
        self.scorre.goto(0, 210)
        self.scorre.write(f"Score:{self.SCORE}",align="center",font =("Arial",18,"normal"))
        self.scorre.ht()
    def new_score(self):
        self.scorre.clear()
        self.scorre.goto(0, 210)
        self.scorre.write(f"Score:{self.SCORE}", align="center",font =("Arial",18,"normal"))
