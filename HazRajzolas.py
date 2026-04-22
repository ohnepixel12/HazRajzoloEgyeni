import turtle

turtle.pensize(4)
turtle.color("red")
turtle.speed(0)

#negyzet
i=0

while i<4:
    turtle.forward(100)
    turtle.left(-90)
    i+=1

turtle.left(45)
turtle.forward(72)
turtle.right(90)
turtle.forward(72)

turtle.done()
