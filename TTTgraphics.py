from codinglib import *
from random import *
WINDOW_Y=900
WINDOW_X=900
H_ONE_THIRD=WINDOW_X/3
H_TWO_THIRD=2*WINDOW_X/3
V_ONE_THIRD=WINDOW_Y/3
V_TWO_THIRD=2*WINDOW_Y/3
player_one_win = False
player_two_win = False
win = False
menu = True
play = False
winscreen = False
losescreen = False
is_player_turn = True
play_button=load_image("play.png")
spots = ["1","2","3","4","5","6","7","8","9"]
re_spots_x = []
re_spots_o = []
win_lose_wait_time = 0
play_time = 0
playerwinscore = 0
playerlosescore = 0
scored = False
def main():
    set_font_size(20)
    global menu,play, is_player_turn, spots, re_spots_x, re_spots_o, player_one_win, player_two_win, scored, win, winscreen, losescreen, win_lose_wait_time, play_time, playerwinscore, playerlosescore
    clear()
    if menu and not play and not scored:
        draw_image(play_button, WINDOW_X / 2, WINDOW_Y / 2, 182, 41)
        if is_key_pressed("p") or is_mouse_pressed() and (WINDOW_X / 2 - 364 / 2) < mouse_x() < (WINDOW_X / 2 + 364 / 2) and (-82 + WINDOW_Y) / 2 < mouse_y() < (82 + WINDOW_Y) / 2:
            menu = False
            play = True
    if play and not scored:
        play_time += 1
    if play and not menu and play_time > 50 and not scored:
        draw_line(0,V_ONE_THIRD,WINDOW_X,V_ONE_THIRD)
        draw_line(0, V_TWO_THIRD, WINDOW_X, V_TWO_THIRD)
        draw_line(H_ONE_THIRD,0,H_ONE_THIRD,WINDOW_Y)
        draw_line(H_TWO_THIRD,0,H_TWO_THIRD,WINDOW_Y)
        if is_player_turn:
            if is_mouse_pressed() and 0 < mouse_x() < WINDOW_X/3 and 0 < mouse_y() < WINDOW_Y/3:
                if "1" in spots:
                    spots.remove("1")
                    re_spots_x.append("1")
                    is_player_turn = False
            if is_mouse_pressed() and WINDOW_X/3 < mouse_x() < 2*WINDOW_X/3 and 0 < mouse_y() < WINDOW_Y/3:
                if "2" in spots:
                    spots.remove("2")
                    re_spots_x.append("2")
                    is_player_turn = False
            if is_mouse_pressed() and 2*WINDOW_X/3 < mouse_x() < WINDOW_X and 0 < mouse_y() < WINDOW_Y/3:
                if "3" in spots:
                    spots.remove("3")
                    re_spots_x.append("3")
                    is_player_turn = False
            if is_mouse_pressed() and 0 < mouse_x() < WINDOW_X/3 and WINDOW_Y/3 < mouse_y() < 2*WINDOW_Y/3:
                if "4" in spots:
                    spots.remove("4")
                    re_spots_x.append("4")
                    is_player_turn = False
            if is_mouse_pressed() and WINDOW_X/3 < mouse_x() < 2*WINDOW_X/3 and WINDOW_Y/3 < mouse_y() < 2*WINDOW_Y/3:
                if "5" in spots:
                    spots.remove("5")
                    re_spots_x.append("5")
                    is_player_turn = False
            if is_mouse_pressed() and 2*WINDOW_X/3 < mouse_x() < WINDOW_X and WINDOW_Y/3 < mouse_y() < 2*WINDOW_Y/3:
                if "6" in spots:
                    spots.remove("6")
                    re_spots_x.append("6")
                    is_player_turn = False
            if is_mouse_pressed() and 0 < mouse_x() < WINDOW_X/3 and 2*WINDOW_Y/3 < mouse_y() < WINDOW_Y:
                if "7" in spots:
                    spots.remove("7")
                    re_spots_x.append("7")
                    is_player_turn = False
            if is_mouse_pressed() and WINDOW_X/3 < mouse_x() < 2*WINDOW_X/3 and 2*WINDOW_Y/3 < mouse_y() < WINDOW_Y:
                if "8" in spots:
                    spots.remove("8")
                    re_spots_x.append("8")
                    is_player_turn = False
            if is_mouse_pressed() and 2*WINDOW_X/3 < mouse_x() < WINDOW_X and 2*WINDOW_Y/3 < mouse_y() < WINDOW_Y:
                if "9" in spots:
                    spots.remove("9")
                    re_spots_x.append("9")
                    is_player_turn = False
            if not is_player_turn:
                bot_choice = choice(spots)
                if bot_choice == "1":
                    spots.remove("1")
                    re_spots_o.append("1")
                    is_player_turn = True
                if bot_choice == "2":
                    spots.remove("2")
                    re_spots_o.append("2")
                    is_player_turn = True
                if bot_choice == "3":
                    spots.remove("3")
                    re_spots_o.append("3")
                    is_player_turn = True
                if bot_choice == "4":
                    spots.remove("4")
                    re_spots_o.append("4")
                    is_player_turn = True
                if bot_choice == "5":
                    spots.remove("5")
                    re_spots_o.append("5")
                    is_player_turn = True
                if bot_choice == "6":
                    spots.remove("6")
                    re_spots_o.append("6")
                    is_player_turn = True
                if bot_choice == "7":
                    spots.remove("7")
                    re_spots_o.append("7")
                    is_player_turn = True
                if bot_choice == "8":
                    spots.remove("8")
                    re_spots_o.append("8")
                    is_player_turn = True
                if bot_choice == "9":
                    spots.remove("9")
                    re_spots_o.append("9")
                    is_player_turn = True
        if play and not scored: # draw X's
            set_font_size(20)
            if "1" in re_spots_x:
                draw_text("X", WINDOW_X/6, WINDOW_Y/6)
            if "2" in re_spots_x:
                draw_text("X", 3*WINDOW_X/6, WINDOW_Y/6)
            if "3" in re_spots_x:
                draw_text("X", 5*WINDOW_X/6, WINDOW_Y/6)
            if "4" in re_spots_x:
                draw_text("X", WINDOW_X/6, 3*WINDOW_Y/6)
            if "5" in re_spots_x:
                draw_text("X", 3*WINDOW_X/6, 3*WINDOW_Y/6)
            if "6" in re_spots_x:
                draw_text("X", 5*WINDOW_X/6, 3*WINDOW_Y/6)
            if "7" in re_spots_x:
                draw_text("X", WINDOW_X/6, 5*WINDOW_Y/6)
            if "8" in re_spots_x:
                draw_text("X", 3*WINDOW_X/6, 5*WINDOW_Y/6)
            if "9" in re_spots_x:
                draw_text("X", 5*WINDOW_X/6, 5*WINDOW_Y/6)
        if play: # draw O's
            if "1" in re_spots_o:
                draw_text("O", WINDOW_X/6, WINDOW_Y/6)
            if "2" in re_spots_o:
                draw_text("O", 3*WINDOW_X/6, WINDOW_Y/6)
            if "3" in re_spots_o:
                draw_text("O", 5*WINDOW_X/6, WINDOW_Y/6)
            if "4" in re_spots_o:
                draw_text("O", WINDOW_X/6, 3*WINDOW_Y/6)
            if "5" in re_spots_o:
                draw_text("O", 3*WINDOW_X/6, 3*WINDOW_Y/6)
            if "6" in re_spots_o:
                draw_text("O", 5*WINDOW_X/6, 3*WINDOW_Y/6)
            if "7" in re_spots_o:
                draw_text("O", WINDOW_X/6, 5*WINDOW_Y/6)
            if "8" in re_spots_o:
                draw_text("O", 3*WINDOW_X/6, 5*WINDOW_Y/6)
            if "9" in re_spots_o:
                draw_text("O", 5*WINDOW_X/6, 5*WINDOW_Y/6)
        if ("1" in re_spots_x and "2" in re_spots_x and "3" in re_spots_x) or \
            ("4" in re_spots_x and "5" in re_spots_x and "6" in re_spots_x) or \
            ("7" in re_spots_x and "8" in re_spots_x and "9" in re_spots_x) or \
            ("1" in re_spots_x and "4" in re_spots_x and "7" in re_spots_x) or \
            ("2" in re_spots_x and "5" in re_spots_x and "8" in re_spots_x) or \
            ("3" in re_spots_x and "6" in re_spots_x and "9" in re_spots_x) or \
            ("1" in re_spots_x and "5" in re_spots_x and "9" in re_spots_x) or \
            ("3" in re_spots_x and "5" in re_spots_x and "7" in re_spots_x):
            player_one_win = True
            win = True
        if ("1" in re_spots_o and "2" in re_spots_o and "3" in re_spots_o) or \
            ("4" in re_spots_o and "5" in re_spots_o and "6" in re_spots_o) or \
            ("7" in re_spots_o and "8" in re_spots_o and "9" in re_spots_o) or \
            ("1" in re_spots_o and "4" in re_spots_o and "7" in re_spots_o) or \
            ("2" in re_spots_o and "5" in re_spots_o and "8" in re_spots_o) or \
            ("3" in re_spots_o and "6" in re_spots_o and "9" in re_spots_o) or \
            ("1" in re_spots_o and "5" in re_spots_o and "9" in re_spots_o) or \
            ("3" in re_spots_o and "5" in re_spots_o and "7" in re_spots_o):
            player_two_win = True
            win = True
        if win and player_one_win:
            winscreen = True
            win = False
            play = False
            player_one_win = False
        if win and player_two_win:
            losescreen = True
            win = False
            play = False
            player_two_win = False
    if winscreen:
        draw_text("WIN", WINDOW_X/2, WINDOW_Y/2)
        if is_mouse_pressed() and win_lose_wait_time > 50:
            menu = True
            winscreen = False
            spots = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
            re_spots_x = []
            re_spots_o = []
            win_lose_wait_time = 0
            play_time = 0
            playerwinscore += 1
        win_lose_wait_time += 1

    if losescreen:
        draw_text("LOSE", WINDOW_X/2, WINDOW_Y/2)
        if is_mouse_pressed() and win_lose_wait_time > 50:
            losescreen = False
            menu = True
            spots = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
            re_spots_x = []
            re_spots_o = []
            win_lose_wait_time = 0
            play_time = 0
            playerlosescore += 1
        win_lose_wait_time += 1

    if is_key_pressed("q"):
        coding_quit()
    if is_key_pressed("r"):
        playerwinscore = 0
        playerlosescore = 0
    if is_key_pressed("s"):
        scored = True
    if scored:
        scoreingame = str(playerwinscore)+":"+str(playerlosescore)
        draw_text("SCORE", WINDOW_X/2, (WINDOW_Y/2)-20)
        draw_text(scoreingame, WINDOW_X/2, (WINDOW_Y/2)+20)
    if is_key_pressed("h"):
        scored = False

start_graphics(main, framerate=60, width=WINDOW_X, height=WINDOW_Y)