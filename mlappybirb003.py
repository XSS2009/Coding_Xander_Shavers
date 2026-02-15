from codinglib import*
from pygame import mixer
from random import*
from time import*
playlist = ["C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Azorius+Theme+(W_U).mp3",
            "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Battle+Theme+1.mp3",
            "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Battle+Theme+2.mp3",
            "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Battle+Theme+3.mp3",
            "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Battle+Theme+4.mp3",
            "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Boros+Theme+(R_W).mp3"]

mtg = load_image("mtg.png")
victory = load_image("mtga_tips_en_01-removebg-preview-removebg-preview.png")
play_button = load_image("Decks tab.png")
bird = load_image("638061962219215658-removebg (1).png")
defeat = load_image("portable-hole-bug-made-me-lose-the-game-after-casting-it-v0-4jaj12s3877a1-removebg-preview.png")
spawn_first_pipe = False
triggered = False
restart = False
vdmusic = False
start = True
readysecondpipe = False
hack = False
menu = True
on_screen = True
on_screen1 = True
on_screen2 = True
scored = False
scored1 = False
scored2 = False
play = False
timerfor2ndpipe = False
playing = True
WINDOW_X = 1500
WINDOW_Y = 1000
vy = 0
ay = -1
z = 0
z1 = 0
z2 = 0
wait = 0
wait1 = 0
wait2 = 0
seconds = 0
obsx = WINDOW_X
obsx1 = WINDOW_X + WINDOW_X/2
obsx2 = WINDOW_X + WINDOW_X/2
bird_y = 500
obsh = 300
win_threshold = 10
vx = 10
obs_y = randint(200, WINDOW_Y-400)
obs_y1 = randint(200, WINDOW_Y-400)
obs_y2 = randint(200, WINDOW_Y-400)
score = 0
waitscreen = 100
pipes = []
flying = 3
tilt = 0
timer = 0
count = 0


class Pipes(object):
    def __init__(self, x, y, w, h, x1, y1, h1):
        self.w = w
        self.h = h
        self.x = x
        self.y = y
        self.x1 = x1
        self.y1 = y1
        self.h1 = h1

    def draw(self):
        set_fill_color(1, 0, 0)
        draw_rectangle(self.x, self.y, self.w, self.h)
        set_fill_color(0, 0, 0)
        draw_rectangle(self.x1, self.y1, self.w, self.h1)

    def move(self):
        self.x -= vx
        self.x1 -= vx

    def __delete__(self, instance):
        Pipes.__delete__()


def main():
    global menu, bird_y, start, timer, vdmusic, play, restart, seconds, spawn_first_pipe, count, triggered, timerfor2ndpipe, vy, playing, readysecondpipe, obsx, vx, obs_y, wait, on_screen, z, score, scored, hack, tilt, flying, obs_y1, obsx2, obs_y2, obsx1, scored1, scored2, on_screen2, on_screen1, wait1, z2, wait2, z1
    clear()
    set_font("papyrus")
    set_font_size(30)
    set_stroke_color(1, 1, 1)
    try:
        if menu:
            set_clear_color(0, 0, 0)
        if restart:
            start = True  # sets start to true
            restart = False  # turns off restart
        if start:
            mixer.init(44100, -16, 3)
            mixer.music.load("C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Main+Theme.mp3")
            mixer.music.play(-1)
            mixer.music.set_volume(0.99999999999999999)
            vdmusic = False  # plays home theme and sets the conditions to allow victory and defeat themes to play
        if menu:
            draw_image(mtg, WINDOW_X/2, WINDOW_Y/4, 828/2, 256/2)
            draw_image(play_button, WINDOW_X/2, WINDOW_Y/2, 182, 41)
            score = 0
            if is_key_pressed("p") or is_mouse_pressed() and (WINDOW_X/2-364/2) < mouse_x() < (WINDOW_X/2+364/2) and (-82+WINDOW_Y)/2 < mouse_y() < (82 + WINDOW_Y)/2:
                bird_y = WINDOW_Y/2
                vy = 0
                menu = False
                playing = False
                play = False
                mixer.init(44100, -16, 2)  # waitscreen theme
                mixer.music.load("C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Confrontation.mp3")
                mixer.music.play(1)
                pipes.clear()
                clear()
                for v in range(randint(0, waitscreen)):
                    seconds += 1
                    clear()
                    bird_y = WINDOW_Y/2
                    vy = 0
                    draw_text(str(seconds), WINDOW_X/2, WINDOW_Y/10)
                    sleep(0.001)
                if not menu:
                    play = True
                    scored = False
                    playing = True
                    bird_y = WINDOW_Y/2
                    vy = 0
                    obsx = WINDOW_X
                    pipes.clear()
                    mixer.init(44100, -16, 6)  # sets up battle theme
                    mixer.music.load(playlist[randint(0, len(playlist) - 1)])
                    mixer.music.play(-1)
                    score = 0
                    tilt = 0
                    readysecondpipe = False
                    triggered = True
                    obsx1 = 4*WINDOW_X/3 + WINDOW_X/15
                    obsx2 = 5*WINDOW_X/3 + 2*WINDOW_X/15
                    hack = False
                    obs_y = randint(0, 10*(WINDOW_Y-obsh))/10
                    pipes.append(Pipes(obsx, 0, WINDOW_X/15, WINDOW_Y, obsx, obs_y, obsh))  # drawing the first pipe
                    pipes.append(Pipes(obsx1, 0, WINDOW_X/15, WINDOW_Y, obsx1, obs_y1, obsh))  # 2nd pipe
                    pipes.append(Pipes(obsx2, 0, WINDOW_X/15, WINDOW_Y, obsx2, obs_y2, obsh))  # 3rd pipe
        if not menu and play:  # playing the game
            set_stroke_width(-1)
            if not playing:
                readysecondpipe = False
                triggered = True
            if playing:  # 1st pipe functionality
                vx = 10
                obsx -= vx
                for one_of_them in pipes:
                    one_of_them.draw()
                    one_of_them.move()
                if abs(WINDOW_X/2 - obsx) < 11:
                    if obsh > bird_y-obs_y > 0 and not scored:
                        score += 1
                        scored = True
                    if not obsh > bird_y-obs_y > 0:
                        playing = False
                if obsx < WINDOW_X/2 and triggered:
                    timerfor2ndpipe = True
                if obsx < 2*WINDOW_X/3:
                    triggered = False
                if timerfor2ndpipe:
                    timer = randint(30, 40)
                    count = 0
                    count += 1
                if timer < count:
                    readysecondpipe = True
                    count = 0
                    timerfor2ndpipe = False
                if obsx < 0:
                    wait += 1
                    if on_screen:
                        z = randint(19, 20)
                        on_screen = False
                        scored = False
                if wait > z:
                    obs_y = randint(0, 10*(WINDOW_Y-obsh))/10
                    obsx = WINDOW_X
                    wait = 0
                    on_screen = True
                    pipes.append(Pipes(obsx, 0, WINDOW_X/15, WINDOW_Y, obsx, obs_y, obsh))
            if playing:  # 2nd pipe functionality
                obsx1 -= vx
                if abs(WINDOW_X/2 - obsx1) < 11:
                    if obsh > bird_y-obs_y1 > 0 and not scored1:
                        score += 1
                        scored1 = True
                    if not obsh > bird_y-obs_y1 > 0:
                        playing = False
                if obsx1 < 0:
                    wait1 += 1
                    if on_screen1:
                        z1 = randint(19, 20)
                        on_screen1 = False
                        scored1 = False
                if wait1 > z1:
                    obs_y1 = randint(0, 10*(WINDOW_Y-obsh))/10
                    obsx1 = WINDOW_X
                    wait1 = 0
                    on_screen1 = True
                    pipes.append(Pipes(obsx1, 0, WINDOW_X/15, WINDOW_Y, obsx1, obs_y1, obsh))
            if playing:  # 3rd pipe functionality
                obsx2 -= vx
                if abs(WINDOW_X/2 - obsx2) < 11:
                    if obsh > bird_y-obs_y2 > 0 and not scored2:
                        score += 1
                        scored2 = True
                    if not obsh > bird_y-obs_y2 > 0:
                        playing = False
                if obsx2 < 0:
                    wait2 += 1
                    if on_screen2:
                        z2 = randint(19, 20)
                        on_screen2 = False
                        scored2 = False
                if wait2 > z2:
                    obs_y2 = randint(0, 10*(WINDOW_Y-obsh))/10
                    obsx2 = WINDOW_X
                    wait2 = 0
                    on_screen2 = True
                    pipes.append(Pipes(obsx2, 0, WINDOW_X/15, WINDOW_Y, obsx2, obs_y2, obsh))
            if playing:
                draw_image(bird, WINDOW_X/2, bird_y, 40, 20.5, tilt+flying)
                draw_text(str(score), WINDOW_X/2, WINDOW_Y/10)
            if flying == 3:
                flying = -3
            else:
                flying = 3
            if is_key_pressed("m"):
                mixer.init(44100, -16, 4)
                mixer.music.load(playlist[randint(0, len(playlist) - 1)])
                mixer.music.play(-1)
            if is_key_pressed("s"):  # plays home theme
                menu = True
                mixer.init(44100, -16, 5)
                mixer.music.load("C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Main+Theme.mp3")
                mixer.music.play(-1)
                seconds = 0
            if is_key_pressed(" ") and playing:  # space bar movement
                vy = 1
                bird_y -= 10
            if playing:  # birb physics
                vy *= randint(106, 111)/100
                bird_y -= ay * vy
                if is_key_pressed(" ") and playing:
                    tilt = -10
                else:
                    tilt = 10+5*abs(flying)
            if bird_y >= WINDOW_Y:
                playing = False
            if not playing or bird_y >= WINDOW_Y:
                if score > win_threshold or hack:
                    draw_image(victory, WINDOW_X/2, WINDOW_Y/2, 662/2, 337/2)
                    if not vdmusic:
                        '''mixer.init(44100, -16, 9)
                        mixer.music.load("C:\\Users\\xande\\Music\\magic music 4\\MtG+Duel+of+the+Planeswalkers+2013+Soundtrack+Bonus+-+Win+Loop.mp3")
                        mixer.music.play(-1)'''
                        vdmusic = True  # plays victory music

                else:
                    draw_image(defeat, WINDOW_X/2, WINDOW_Y/2, 736/2, 339/2)
                    if not vdmusic:
                        '''mixer.init(44100, -16, 10)
                        mixer.music.load("C:\\Users\\xande\\Music\\magic music 4\\MtG+Duel+of+the+Planeswalkers+2013+Soundtrack+Bonus+-+Lose+Loop.mp3")
                        mixer.music.play(-1)'''
                        vdmusic = True  # plays defeat music
                set_font_size(12)
                draw_text("Press anywhere to continue...", WINDOW_X/2 - 135, 3 * WINDOW_Y/4)
                vx = 0
                obsx = WINDOW_Y
                readysecondpipe = False
            if is_mouse_pressed() and not playing and 0 < mouse_y() < WINDOW_Y and 0 < mouse_x() < WINDOW_X:
                menu = True
                vy = 0
                obsx = WINDOW_Y
                restart = True  # restarts start
            if is_key_pressed("h"):
                hack = True  # makes instant win
        if is_key_pressed("q"):
            coding_quit()  # makes the code stop
        start = False  # makes if start code only run once
    except FloatingPointError:
        print("Raised when a floating point calculation fails")
    except OverflowError:
        print("Raised when the result of a numeric calculation is too large")
    except ZeroDivisionError:
        print("Raised when the second operator in a division is zero")
    except ArithmeticError:
        print("Raised when an error occurs in numeric calculations")
    except AssertionError:
        print("Raised when an assert statement fails")
    except AttributeError:
        print("Raised when attribute reference or assignment fails")
    except EOFError:
        print("Raised when the input() method hits an 'end of file' condition (EOF)")
    except GeneratorExit:
        print("Raised when a generator is closed (with the close() method)")
    except ImportError:
        print("Raised when an imported module does not exist")
    except TabError:
        print("Raised when indentation consists of tabs or spaces")
    except IndentationError:
        print("Raised when indentation is not correct")
    except IndexError:
        print("Raised when an index of a sequence does not exist")
    except KeyError:
        print("Raised when a key does not exist in a dictionary")
    except KeyboardInterrupt:
        print("Raised when the user presses Ctrl+c, Ctrl+z or Delete")
    except LookupError:
        print("Raised when errors raised cant be found")
    except MemoryError:
        print("Raised when a program runs out of memory")
    except UnboundLocalError:
        print("Raised when a local variable is referenced before assignment")
    except NameError:
        print("Raised when a variable does not exist")
    except NotImplementedError:
        print("Raised when an abstract method requires an inherited class to override the method")
    except OSError:
        print("Raised when a system related operation causes an error")
    except ReferenceError:
        print("Raised when a weak reference object does not exist")
    except RuntimeError:
        print("Raised when an error occurs that do not belong to any specific exceptions")
    except StopIteration:
        print("Raised when the next() method of an iterator has no further values")
    except SyntaxError:
        print("Raised when a syntax error occurs")
    except SystemError:
        print("Raised when a system error occurs")
    except SystemExit:
        print("Raised when the sys.exit() function is called")
    except TypeError:
        print("Raised when two different types are combined")
    except UnicodeEncodeError:
        print("Raised when a unicode encoding problem occurs")
    except UnicodeDecodeError:
        print("Raised when a unicode decoding problem occurs")
    except UnicodeTranslateError:
        print("Raised when a unicode translation problem occurs")
    except UnicodeError:
        print("Raised when a unicode problem occurs")
    except ValueError:
        print("Raised when there is a wrong value in a specified data type")


start_graphics(main, width=WINDOW_X, height=WINDOW_Y, title="Mlappy Birb")
