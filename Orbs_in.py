from codinglib import *
from random import *
import math

WINDOW_X = 900
WINDOW_Y = 900

class Orb:
    def __init__(self):
        side = randint(1, 4)
        if side == 1:
            self.x = randint(0, WINDOW_X)
            self.y = 0
        elif side == 2:
            self.x = randint(0, WINDOW_X)
            self.y = WINDOW_Y
        elif side == 3:
            self.x = 0
            self.y = randint(0, WINDOW_Y)
        else:
            self.x = WINDOW_X
            self.y = randint(0, WINDOW_Y)

        cx = WINDOW_X / 2
        cy = WINDOW_Y / 2
        vx = cx - self.x
        vy = cy - self.y
        length = math.sqrt(vx*vx + vy*vy)
        if length == 0:
            length = 1
        self.vx = vx / length
        self.vy = vy / length
        self.speed = 4
        self.hit = False

    def move(self):
        self.x += self.vx * self.speed
        self.y += self.vy * self.speed

    def draw(self):
        draw_circle(self.x, self.y, 10)

    def at_center(self):
        cx = WINDOW_X / 2
        cy = WINDOW_Y / 2
        d = math.sqrt((self.x - cx)**2 + (self.y - cy)**2)
        if d < 10:
            self.hit = True
        else:
            self.hit = False

orbs = []

def main():
    set_stroke_color(1,0,0)
    set_fill_color(1,0,0)
    set_clear_color(0,0,0,0.01)
    clear()

    if is_mouse_pressed() or is_key_pressed("o"):
        orbs.append(Orb())

    i = 0
    while i < len(orbs):
        orbs[i].move()
        orbs[i].at_center()
        if orbs[i].hit:
            orbs.pop(i)
        else:
            orbs[i].draw()
            i += 1

    if is_key_pressed("q"):
        coding_quit()

start_graphics(main, framerate=60, width=WINDOW_X, height=WINDOW_Y)