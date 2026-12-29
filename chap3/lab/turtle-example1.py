# This is a first example to use turle in Python
# You have to install the module turtle to run this program
# This example produce an on-screen drawing

import turtle as t

t.speed('fastest')
t.forward(20)
t.right(72)
t.forward(20)
t.right(72)
t.forward(20)
t.right(72)
t.forward(20)
t.right(72)
t.forward(20)
t.circle(20,steps=8)
screen = t.Screen()
screen.exitonclick()
