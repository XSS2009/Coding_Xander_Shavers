from codinglib import *
from random import *
from math import *

WINDOW_X = 1200
WINDOW_Y = 1200
maxsquare = 0
timesthrough = 0
class Square:
    def __init__(self, size, speed):
        self.x = WINDOW_X/2
        self.y = WINDOW_Y/2
        angle = uniform(0, 2*pi)
        self.vx = cos(angle)
        self.vy = sin(angle)
        self.size = size
        self.speed = speed
        self.hit = False
        self.r = random()
        self.g = random()
        self.b = random()

    def move(self):
        self.x += self.vx * self.speed
        self.y += self.vy * self.speed

    def draw(self):
        set_stroke_color(self.r, self.g, self.b)
        set_fill_color(self.r, self.g, self.b)
        draw_rectangle(self.x - self.size/2, self.y - self.size/2, self.size, self.size)

    def at_edge(self):
        if self.x < 0 or self.x > WINDOW_X or self.y < 0 or self.y > WINDOW_Y:
            self.hit = True
        else:
            self.hit = False

squares = [Square(200, 1.25)]

def main():
    global maxsquare, timesthrough
    set_clear_color(0, 0, 0, 0.05)
    clear()

    new_squares = []
    i = 0
    while i < len(squares):
        squares[i].move()
        squares[i].at_edge()
        if not squares[i].hit:
            squares[i].draw()
            new_squares.append(squares[i])
        else:
            if squares[i].size > 6:
                for j in range(2):
                    new_squares.append(Square(squares[i].size * 0.95, squares[i].speed * 1.1))
        i += 1

    squares[:] = new_squares

    if is_key_pressed("q"):
        coding_quit()
    if maxsquare <= len(new_squares):
        maxsquare = len(new_squares)
    if is_key_pressed(" ") or timesthrough%100 == 0:
        print(maxsquare)
    timesthrough += 1


start_graphics(main, framerate=600, width=WINDOW_X, height=WINDOW_Y)
