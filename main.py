import turtle
import math
import colorsys
import time
import recorder

# Screen setup
screen = turtle.Screen()
screen.setup(800, 800)
screen.bgcolor("black")
screen.title("Rainbow Flower Animation")
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.pensize(1)

# Animation settings
PETALS = 16
LAYERS = 8
LENGTH = 230
WIDTH = 65
POINTS = 61           # points per petal curve

STEP = 15             # points drawn before the screen refreshes (smaller = slower drawing)
DELAY = 0.02          # pause after every refresh, so you can watch the flower being drawn
SPIN_FRAMES = 150     # after drawing, the flower spins (150 frames = 5 seconds of video)
SPEED = 1.0           # degrees of rotation per frame while spinning

# The video is saved next to main.py when the animation ends
recorder.start("spinning_rainbow_flower", every=1, zoom=2.2)


def rainbow_color(hue):
    r, g, b = colorsys.hsv_to_rgb(hue % 1, 1, 1)
    return (r, g, b)


def show():
    screen.update()
    time.sleep(DELAY)


# Draw one petal (slow=True: the pen is shown moving along the curve)
def draw_petal(angle, layer, hue, slow=False):

    scale = 0.45 + (layer / LAYERS) * 0.55

    pen.penup()

    for i in range(POINTS):
        t = math.pi * i / (POINTS - 1)

        x = LENGTH * scale * math.sin(t)
        y = WIDTH * scale * math.sin(t) * math.cos(t)

        # Rotate petal
        a = math.radians(angle)

        rx = x * math.cos(a) - y * math.sin(a)
        ry = x * math.sin(a) + y * math.cos(a)

        if i == 0:
            pen.goto(rx, ry)
            pen.pendown()
        else:
            pen.goto(rx, ry)

        if slow and i % STEP == 0:
            show()

    pen.penup()


# Draw complete flower (slow=True: petal by petal, layer by layer)
def draw_flower(rotation, slow=False):

    pen.clear()

    for p in range(PETALS):

        angle = p * (360 / PETALS) + rotation

        hue = p / PETALS

        for layer in range(LAYERS):

            color = rainbow_color(hue + layer * 0.012)

            pen.pencolor(color)

            draw_petal(angle, layer, hue, slow)

    # Center circle
    pen.penup()
    pen.goto(0, -38)
    pen.pendown()
    pen.pencolor("black")
    pen.fillcolor("black")
    pen.begin_fill()
    pen.circle(38)
    pen.end_fill()
    pen.penup()


# Part 1: the flower draws itself slowly
draw_flower(0, slow=True)
screen.update()

# Part 2: the finished flower spins (it is cleared and redrawn on every frame)
recorder.redraw_mode(True)
rotation = 0

for frame in range(SPIN_FRAMES):

    rotation += SPEED

    draw_flower(rotation)

    screen.update()

recorder.stop(hold=2)
turtle.done()
