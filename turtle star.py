import turtle

pen = turtle.Turtle()
turtle.bgcolor("black")
colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
pen.speed(0)

for i in range(200):
    pen.color(colors[i % len(colors)])
    pen.forward(i * 2)
    pen.right(144)  

turtle.done()