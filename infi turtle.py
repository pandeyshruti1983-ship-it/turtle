import turtle

pen = turtle.Turtle()
turtle.bgcolor("black")
colors = ["red","orange","yellow","green","blue","indigo","violet"]
pen.speed(0)

for i in range(360):
    pen.color(colors[i % len(colors)])
    pen.forward(i)
    pen.right(59)
    pen.forward(i)
    pen.right(59)

turtle.done()
