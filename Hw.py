import turtle
t = turtle.Turtle()
turtle.Screen().bgcolor("black")
t.speed(2)

t.fillcolor("red")
t.begin_fill()
for _ in range (3):
    t.forward(100)
    t.left(120)
t.end_fill()

t.fillcolor("green")
t.begin_fill()
for _ in range (2):
    t.forward(150)
    t.left(90)
    t.forward(80)
    t.left(90)
t.end_fill()

t.fillcolor("blue")
t.begin_fill()
for _ in range(6):
    t.forward(70)
    t.left(60)
t.end_fill()

turtle.done()