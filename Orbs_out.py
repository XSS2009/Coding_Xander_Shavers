from codinglib import *
from random import *
from math import *

WINDOW_X = 900
WINDOW_Y = 900

angle = 0
radius = 200

class Orb:
    def __init__(self):
        self.x = WINDOW_X/2
        self.y = WINDOW_Y/2
        mx = WINDOW_X/2 + radius*cos(angle)
        my = WINDOW_Y/2 + radius*sin(angle)
        vx = (mx - self.x)/100
        vy = (my - self.y)/100
        length = sqrt(vx*vx + vy*vy)
        if length == 0:
            length = 1
        self.vx = vx/100*length
        self.vy = vy/100*length
        self.speed = randint(2,12)
        self.hit = False

    def move(self):
        self.speed = randint(2,12)
        self.x += self.vx*self.speed
        self.y += self.vy*self.speed

    def draw(self):
        draw_circle(self.x, self.y, 10)

    def at_edge(self):
        if self.x < 0 or self.x > WINDOW_X or self.y < 0 or self.y > WINDOW_Y:
            self.hit = True
        else:
            self.hit = False

orbs = []

def main():
    global angle
    set_stroke_color(1,0,0)
    set_fill_color(1,0,0)
    set_clear_color(0,0,0,0.01)
    clear()

    if is_key_pressed("a"):
        angle -= 0.05
    if is_key_pressed("d"):
        angle += 0.05

    if is_mouse_pressed() or is_key_pressed(" "):
        orbs.append(Orb())

    new_orbs = []
    i = 0
    while i < len(orbs):
        orbs[i].move()
        orbs[i].at_edge()
        if not orbs[i].hit:
            orbs[i].draw()
            new_orbs.append(orbs[i])
        i += 1

    orbs[:] = new_orbs

    if is_key_pressed("q"):
        coding_quit()

start_graphics(main, framerate=600, width=WINDOW_X, height=WINDOW_Y)