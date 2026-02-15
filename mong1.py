from pygame.mixer import*
from codinglib import*
from random import*
from math import*
from cmath import*
from time import*
WINDOW_X = 1500
WINDOW_Y = 1000
waittime = 0.0
score = 0
win_threshold = 3
player_x = WINDOW_X/2
playing = False
lazy = False
pressed2 = False
pressed = False
pressed1 = False
playing1 = False
game_play = False
menu = True
loading = False
load = False
start_menu_music = False
vdmusic = True
victory = load_image("mtga_tips_en_01-removebg-preview-removebg-preview.png")
defeat = load_image("portable-hole-bug-made-me-lose-the-game-after-casting-it-v0-4jaj12s3877a1-removebg-preview.png")
playing_background = load_image("playing.png")
paddles = load_image("Paddle.png")
menu_background = load_image("kami_background_for_menu.png")
menu_background_logo = load_image("kamimenulogo.png")
play_button = load_image("play.png")
ball = load_image("ball (1).png")
playlist = ["Kami//And+We+Glow+_+Kamigawa_+Neon+Dynasty+Official+Soundtrack.mp3",
            "Kami/Lands+of+Kamigawa+_+Kamigawa_+Neon+Dynasty+Official+Soundtrack.mp3"]
ballzz = []
obbies = []


class Obstacle(object):
    def __init__(self, x, x2, y):
        self.y = y
        self.x = x
        self.x2 = x2
        self.vx = -10
        self.vx1 = 10

    def draw(self):
        set_stroke_width(6)
        draw_line(self.x, self.y, self.x2, self.y)

    def move(self):
        self.x += self.vx
        self.x2 += self.vx1
        if 0 > self.x or self.x > WINDOW_X:
            self.vx *= -1
        if 0 > self.x2 or self.x2 > WINDOW_X:
            self.vx1 *= -1


class Ballz(object):
    def __init__(self, vx, vy, x, y):
        global score
        score = 0  # resetting the score
        self.vx = vx
        self.vy = vy
        self.x = x
        self.y = y
        self.r = int(30 * 1.41421356237)
        self.angle = 0
        self.direction = randint(1, 4)  # setting up the different directions
        if self.direction == 1:
            self.vx *= -1
        if self.direction == 2:
            self.vy *= -1
        if self.direction == 3:
            self.vx *= -1
            self.vy *= -1

    def draw(self):
        global score
        draw_image(ball, self.x, self.y, 30, 30, self.angle)  # draws the ball
        draw_image(paddles, self.x-50, 0)  # draws the computer paddle
        # draw_rectangle(self.x-50, 0, 100, 30)

    def __eq__(self, other):
        return (self.x == other.x) and (self.y == other.y) and (type(self) == type(other))

    def __ge__(self, other):
        return (self.x >= other.x) and (self.y >= other.y) and (type(self) >= type(other))

    def __le__(self, other):
        return (self.x <= other.x) and (self.y <= other.y) and (type(self) <= type(other))

    def __gt__(self, other):
        return (self.x > other.x) and (self.y > other.y) and (type(self) > type(other))

    def __lt__(self, other):
        return (self.x < other.x) and (self.y < other.y) and (type(self) < type(other))

    def move(self):
        self.x += self.vx
        self.y += self.vy
        if self.x > WINDOW_X-self.r or self.x < self.r:
            self.vx *= -1 * randint(89, 111)/100
        if self.y < self.r+41:
            self.vy *= -1 * randint(89, 111)/100
        self.angle += 60


def main():
    global menu, start_menu_music, loading, waittime, load, playing, game_play, player_x, score, playing1, vdmusic, lazy, pressed, pressed1, pressed2
    clear()
    set_clear_color(0, 0, 0)
    set_font("papyrus")
    if not start_menu_music and menu:
        init(44100, -16, 2)
        music.load("C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Main+Theme.mp3")  # main menu theme
        music.play(-1)
        start_menu_music = True  # Makes it only trigger once
        ballzz.clear()  # clears ballzz list
        obbies.clear()  # clears list
    if not menu:
        start_menu_music = False

    if menu:
        draw_image(menu_background, 0, 0, 0, 0, 0)  # draws images
        draw_image(menu_background_logo, 0, 0, 0, 375)
        draw_image(play_button, WINDOW_X/2, WINDOW_Y/2, 182, -141)
        if is_key_pressed("p") or is_mouse_pressed() and (WINDOW_X/2-364/2) < mouse_x() < (WINDOW_X/2+364/2) and (141+((-82+WINDOW_Y)/2)) < mouse_y() < (141+((82 + WINDOW_Y)/2)):  # button
            menu = False
            load = True
            vdmusic = False
            waittime = 0  # resets the waittime timer
            clear()
            music.load("C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Confrontation.mp3")
            music.play(1)

    if loading:
        load = False
        while waittime < 200:  # wait screen
            clear()
            enable_stroke()
            enable_fill()
            set_fill_color(1, 1, 1)
            set_font_size(20)
            set_stroke_color(1, 1, 1)
            draw_text("Loading...", WINDOW_X/2, WINDOW_Y/2)
            draw_text(str(waittime), WINDOW_X/2, 100+WINDOW_Y/2)
            waittime += 0.1
            print(str(waittime))
            set_font_size(15)
        game_play = True  # starts game
        playing = True
        playing1 = True
        loading = False
        music.load(playlist[randint(0, len(playlist) - 1)])
        music.play(-1)
        if is_key_pressed("s"):
            menu = True
            game_play = False
            playing = False
        ballzz.append(Ballz(10, 10, WINDOW_X/2, WINDOW_Y/2))
        obbies.append(Obstacle((WINDOW_X/2)-100, (WINDOW_X/2)+100, WINDOW_Y/2))
        obbies.append(Obstacle((WINDOW_X/2)-200, (WINDOW_X/2)+200, (WINDOW_Y/2)-150))
        obbies.append(Obstacle((WINDOW_X/2), (WINDOW_X/2), (WINDOW_Y/2)+150))

    if load:
        loading = True
        clear()
        enable_stroke()
        enable_fill()
        set_fill_color(1, 1, 1)
        set_font_size(20)
        set_stroke_color(1, 1, 1)
        player_x = WINDOW_X/2

    if game_play:
        draw_image(playing_background, 0, 0)
        if is_key_pressed("l"):
            lazy = True
        if is_key_pressed("n"):
            lazy = False
        if is_key_pressed("a") and player_x > 50:  # movement to the left
            player_x -= 25
        if is_key_pressed("d") and player_x < WINDOW_X-50:  # movement to the right
            player_x += 25
        draw_image(paddles, player_x-50, WINDOW_Y-41)  # draws paddle
        for bs in ballzz:  # This statement is dedicated to Mr. Schnur, who deserves a raise
            if bs.y > WINDOW_Y-51-bs.r:
                if abs(bs.x - player_x) < 55:  # scoring
                    score += 1
                    bs.vy *= -1
                else:
                    bs.vy *= -1
                    if not lazy:
                        playing1 = False  # stops game
                        bs.vx = 0
                        bs.vy = 0
                        ballzz.clear()
                        obbies.clear()

        if not playing1:
            set_fill_color(0, 0, 0)
            lazy = False
            draw_rectangle(-WINDOW_X/2, -WINDOW_Y/2, 2*WINDOW_X, 2*WINDOW_Y)
            draw_text("Press anywhere to continue...", WINDOW_X/2 - 135, 3 * WINDOW_Y/4)
            if is_mouse_pressed():
                playing = False  # goes back to menu
            if score < win_threshold:
                draw_image(defeat, WINDOW_X/2, WINDOW_Y/2, 736/2, 339/2)  # defeat screen
            if not vdmusic and score < win_threshold:  # only plays once
                vdmusic = True
                '''init(44100, -16, 10)
                music.load("C:\\Users\\xande\\Music\\magic music 4\\MtG+Duel+of+the+Planeswalkers+2013+Soundtrack+Bonus+-+Lose+Loop.mp3")
                music.play(-1)'''
            if score >= win_threshold:
                draw_image(victory, WINDOW_X/2, WINDOW_Y/2, 662/2, 337/2)
                if not vdmusic:
                    '''init(44100, -16, 9)
                    music.load("C:\\Users\\xande\\Music\\magic music 4\\MtG+Duel+of+the+Planeswalkers+2013+Soundtrack+Bonus+-+Win+Loop.mp3")
                    music.play(-1)'''
                    vdmusic = True

        if is_key_pressed("s") or not playing:
            menu = True
            game_play = False
            playing = False
            print("should be menu")
        if is_key_pressed("=") or is_key_pressed("+"):
            if not pressed1:
                ballzz.append(Ballz(10, 10, WINDOW_X/2, WINDOW_Y/2))
                pressed1 = True
        if not is_key_pressed("=") and not is_key_pressed("+"):
            pressed1 = False

        for all_of_them in ballzz:
            all_of_them.move()  # ball moves and draws
            all_of_them.draw()
            for mbs in obbies:
                if not pressed:
                    mbs.move()  # middle barrier moves and draws
                    mbs.draw()
                    pressed = False
                if abs(mbs.y - all_of_them.y) < all_of_them.r:
                    ''' or (WINDOW_Y - 105)/2 < all_of_them.y < (WINDOW_Y + 105)/2'''  # ball-barrier interaction
                    if int(all_of_them.x) in range(int(mbs.x), int(mbs.x2)) or int(all_of_them.x) in range(int(mbs.x2), int(mbs.x)):
                        all_of_them.vy *= -1
            for a in range(len(ballzz)):
                for b in range(len(ballzz)):
                    if a < b:
                        if not abs(ballzz[a].x - ballzz[b].x) <= 45 and not abs(ballzz[a].y - ballzz[b].y) <= 45:
                            pressed2 = True
                        if abs(ballzz[a].x - ballzz[b].x) <= 45 and abs(ballzz[a].y - ballzz[b].y) <= 45:
                            if pressed2:
                                ballzz[a].vx *= -1
                                ballzz[a].vy *= -1
                                ballzz[b].vx *= -1
                                ballzz[b].vy *= -1
                                pressed2 = False
                                # print("there")

        pressed = False
        if playing1:  # displays the score
            set_font_size(30)
            disable_stroke()
            if score < 10:
                draw_circle((WINDOW_X/2), (WINDOW_Y/2)-10, 25)  # score circle
            else:
                draw_circle((WINDOW_X/2)+20, (WINDOW_Y/2)-10, 35)
            enable_stroke()
            set_stroke_color(0, 0, 0)
            draw_text(str(int(score)), (WINDOW_X/2)-15, WINDOW_Y/2)  # displays the score
            set_font_size(15)
            set_stroke_color(1, 1, 1)
    if is_key_pressed("q"):
        coding_quit()  # quits the program


start_graphics(main, width=WINDOW_X, height=WINDOW_Y, title="Magic: the Gathering Pong Game")
# This game is based on pong. It is a magic themed game. It has two modes: Normal and Lazy
# The default mode is normal. You win the game by getting more than 2 points. You lose if you are unable to.
# to go into lazy mode press l

# Lazy mode makes it, so you don't have to hit the ball.
# to switch to normal mode, press n

# To quit the program press q
# to play the game press play or the p key
# when you win or lose, press anywhere to go back to the main menu.
# Made by Xander Shavers

# Additional Features:

# Add another Ball by pressing + or =
