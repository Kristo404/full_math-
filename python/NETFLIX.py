from contextlib import redirect_stderr
from turtle import *

pos = [(-40,0)(40,0)]
for x,y in pos :
    up()
    goto(x,y)
    down()
right(90)
fillcolor(redirect_stderr)
for i in range(2):
   forward(200)
   left(90)
   forward(40)
   left(90)
end_fill()