from turtle import Turtle

UP = 90
DOWN =270
LEFT =180
RIGHT = 0
SNN = 0

class Snake:
    def __init__(self):
        self.pos = [(0, 0), (-20, 0), (-40, 0)]
        self.tutt = []

        for i in self.pos:
            self.tut = Turtle(shape="square")
            self.tut.color("white")
            self.tut.penup()
            self.tut.goto(i)
            self.tutt.append(self.tut)
    def new_snake(self):
        self.tut = Turtle(shape="square")
        self.tut.color("white")
        self.tut.penup()
        SNN = len(self.tutt)-1
        x1 = self.tutt[SNN].xcor()
        y1 = self.tutt[SNN].ycor()
        self.tut.goto(x1,y1)
        self.tutt.append(self.tut)


    def move(self):
        for i in range(len(self.tutt) - 1, 0, -1):
            a = self.tutt[i - 1].xcor()
            b = self.tutt[i - 1].ycor()
            self.tutt[i].goto(a, b)
        self.tutt[0].forward(20)
    def up(self):
       if self.tutt[0].heading()!= DOWN:
        self.tutt[0].setheading(UP)

    def down(self):
        if self.tutt[0].heading() != UP:
         self.tutt[0].setheading(DOWN)

    def left(self):
        if self.tutt[0].heading() != RIGHT:
         self.tutt[0].setheading(LEFT)

    def right(self):
        if self.tutt[0].heading() != LEFT:
         self.tutt[0].setheading(RIGHT)
    def game_over(self):
        for i in self.tutt:
          i.ht()
        self.tutt1 = Turtle()
        self.tutt1.ht()
        self.tutt1.color("white")
        self.tutt1.write("Game over",align = "center",font = ("Arial",20,"normal"))