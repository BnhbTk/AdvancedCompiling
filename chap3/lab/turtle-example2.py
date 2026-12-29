# This is a first example to use turle in Python
# You have to install the module svg_turtle to run this program
# This example produces an svg drawing

from svg_turtle import SvgTurtle

t = SvgTurtle(500, 500)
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

with open("drawing.svg", "w") as f:
    f.write(t.to_svg())
