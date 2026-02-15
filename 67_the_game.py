from codinglib import *
from random import *

WINDOW_X = 900
WINDOW_Y = 900

COLS = 7
ROWS = 6

CELL_W = WINDOW_X / COLS
CELL_H = WINDOW_Y / ROWS

menu = True
play = False
winscreen = False
losescreen = False
tiescreen = False

pvp_mode = False
pvb_mode = False

is_player_one_turn = True
player_one_win = False
player_two_win = False
tie = False
win = False
play_button=load_image("play.png")

board = [[0 for _ in range(COLS)] for __ in range(ROWS)]

player1score = 0
player2score = 0
tiescore = 0

win_lose_wait_time = 0
play_time = 0

click_lock = False
bot_wait = 0

def main():
    global menu, play, winscreen, losescreen, tiescreen, pvp_mode, pvb_mode, is_player_one_turn, player_one_win, player_two_win, tie, win, board, player1score, player2score, tiescore, win_lose_wait_time, play_time, click_lock, bot_wait

    clear()
    set_font_size(12)

    if menu and not play and not winscreen and not losescreen and not tiescreen:
        draw_text("Welcome to Six Seven: The Game", WINDOW_X/2 - WINDOW_X/6, WINDOW_Y/6)
        draw_text("PvP", 3*WINDOW_X/6, WINDOW_Y/3)

        draw_image(play_button, WINDOW_X / 2, WINDOW_Y / 2, 182, 41)
        draw_image(play_button, WINDOW_X / 2, 2*WINDOW_Y / 3, 182, 41)
        draw_text("PvB", 3 * WINDOW_X / 6, 3 * WINDOW_Y / 5)
        if is_key_pressed("1") or is_mouse_pressed() and (WINDOW_X / 2 - 364 / 2) < mouse_x() < (WINDOW_X / 2 + 364 / 2) and (-82 + WINDOW_Y) / 2 < mouse_y() < (82 + WINDOW_Y) / 2:
            row_index = 0
            while row_index < ROWS:
                col_index = 0
                while col_index < COLS:
                    board[row_index][col_index] = 0
                    col_index = col_index + 1
                row_index = row_index + 1

            pvp_mode = True
            pvb_mode = False
            menu = False
            play = True
            is_player_one_turn = True
            win = False
            player_one_win = False
            player_two_win = False
            tie = False
            win_lose_wait_time = 0
            play_time = 0
            bot_wait = 0

        if is_key_pressed("2") or is_mouse_pressed() and (WINDOW_X / 2 - 364 / 2) < mouse_x() < (WINDOW_X / 2 + 364 / 2) and 2*(-82 + WINDOW_Y) / 3 < mouse_y() < 2*(82 + WINDOW_Y) / 3:
            row_index = 0
            while row_index < ROWS:
                col_index = 0
                while col_index < COLS:
                    board[row_index][col_index] = 0
                    col_index = col_index + 1
                row_index = row_index + 1

            pvp_mode = False
            pvb_mode = True
            menu = False
            play = True
            is_player_one_turn = True
            win = False
            player_one_win = False
            player_two_win = False
            tie = False
            win_lose_wait_time = 0
            play_time = 0
            bot_wait = 0

    if play:
        play_time += 1

        line_col = 1
        while line_col < COLS:
            x = line_col * CELL_W
            draw_line(x, 0, x, WINDOW_Y)
            line_col = line_col + 1

        line_row = 1
        while line_row < ROWS:
            y = line_row * CELL_H
            draw_line(0, y, WINDOW_X, y)
            line_row = line_row + 1

        draw_r = 0
        while draw_r < ROWS:
            draw_c = 0
            while draw_c < COLS:
                value = board[draw_r][draw_c]
                if value == 1:
                    draw_text("X", (draw_c + 0.5) * CELL_W, (draw_r + 0.5) * CELL_H)
                if value == 2:
                    draw_text("O", (draw_c + 0.5) * CELL_W, (draw_r + 0.5) * CELL_H)
                draw_c = draw_c + 1
            draw_r = draw_r + 1

        if is_mouse_pressed() and not click_lock and not win and not tie:
            click_lock = True

            x = mouse_x()
            col = None
            if 0 <= x < WINDOW_X:
                temp_col = int(x // CELL_W)
                if 0 <= temp_col < COLS:
                    col = temp_col

            if col is not None:
                if is_player_one_turn:
                    row_index = ROWS - 1
                    placed = False
                    while row_index >= 0 and not placed:
                        if board[row_index][col] == 0:
                            board[row_index][col] = 1
                            placed = True
                        row_index = row_index - 1
                    if placed:
                        is_player_one_turn = not is_player_one_turn
                else:
                    if pvp_mode:
                        row_index = ROWS - 1
                        placed2 = False
                        while row_index >= 0 and not placed2:
                            if board[row_index][col] == 0:
                                board[row_index][col] = 2
                                placed2 = True
                            row_index = row_index - 1
                        if placed2:
                            is_player_one_turn = not is_player_one_turn

        if not is_mouse_pressed():
            click_lock = False

        if pvb_mode and not is_player_one_turn and not win and not tie:
            bot_wait = bot_wait + 1
            if bot_wait > 15:
                valid_cols = []
                col_index = 0
                while col_index < COLS:
                    if board[0][col_index] == 0:
                        valid_cols.append(col_index)
                    col_index = col_index + 1

                if len(valid_cols) > 0:
                    chosen_col = choice(valid_cols)
                    row_index = ROWS - 1
                    placed_bot = False
                    while row_index >= 0 and not placed_bot:
                        if board[row_index][chosen_col] == 0:
                            board[row_index][chosen_col] = 2
                            placed_bot = True
                        row_index = row_index - 1
                    if placed_bot:
                        is_player_one_turn = True

                bot_wait = 0

        if not win and not tie:
            r = 0
            while r < ROWS and not win:
                c = 0
                while c < COLS and not win:
                    player_here = board[r][c]
                    if player_here != 0:
                        if c + 3 < COLS:
                            if board[r][c+1] == player_here and board[r][c+2] == player_here and board[r][c+3] == player_here:
                                win = True
                                if player_here == 1:
                                    player_one_win = True
                                    player_two_win = False
                                if player_here == 2:
                                    player_two_win = True
                                    player_one_win = False
                        if not win and r + 3 < ROWS:
                            if board[r+1][c] == player_here and board[r+2][c] == player_here and board[r+3][c] == player_here:
                                win = True
                                if player_here == 1:
                                    player_one_win = True
                                    player_two_win = False
                                if player_here == 2:
                                    player_two_win = True
                                    player_one_win = False
                        if not win and r + 3 < ROWS and c + 3 < COLS:
                            if board[r+1][c+1] == player_here and board[r+2][c+2] == player_here and board[r+3][c+3] == player_here:
                                win = True
                                if player_here == 1:
                                    player_one_win = True
                                    player_two_win = False
                                if player_here == 2:
                                    player_two_win = True
                                    player_one_win = False
                        if not win and r - 3 >= 0 and c + 3 < COLS:
                            if board[r-1][c+1] == player_here and board[r-2][c+2] == player_here and board[r-3][c+3] == player_here:
                                win = True
                                if player_here == 1:
                                    player_one_win = True
                                    player_two_win = False
                                if player_here == 2:
                                    player_two_win = True
                                    player_one_win = False
                    c = c + 1
                r = r + 1

        if not win and not tie:
            full = True
            r2 = 0
            while r2 < ROWS and full:
                c2 = 0
                while c2 < COLS and full:
                    if board[r2][c2] == 0:
                        full = False
                    c2 = c2 + 1
                r2 = r2 + 1
            if full:
                tie = True

        if win and player_one_win:
            play = False
            winscreen = True
            player1score = player1score + 1
            win_lose_wait_time = 0

        if win and player_two_win:
            play = False
            losescreen = True
            player2score = player2score + 1
            win_lose_wait_time = 0

        if tie and not win:
            play = False
            tiescreen = True
            tiescore = tiescore + 1
            win_lose_wait_time = 0

        score_text = "P1: " + str(player1score) + "  P2/Bot: " + str(player2score) + "  Ties: " + str(tiescore)
        draw_text(score_text, WINDOW_X/2, 20)

    if winscreen:
        draw_text("PLAYER ONE WINS", WINDOW_X/2, WINDOW_Y/2)
        draw_text("Click to return to menu", WINDOW_X/2, WINDOW_Y/2 + 40)
        win_lose_wait_time = win_lose_wait_time + 1
        if is_mouse_pressed() and win_lose_wait_time > 30:
            row_index = 0
            while row_index < ROWS:
                col_index = 0
                while col_index < COLS:
                    board[row_index][col_index] = 0
                    col_index = col_index + 1
                row_index = row_index + 1

            menu = True
            play = False
            winscreen = False
            losescreen = False
            tiescreen = False
            win_lose_wait_time = 0
            play_time = 0
            is_player_one_turn = True
            player_one_win = False
            player_two_win = False
            tie = False
            win = False
            bot_wait = 0

    if losescreen:
        draw_text("PLAYER TWO / BOT WINS", WINDOW_X/2, WINDOW_Y/2)
        draw_text("Click to return to menu", WINDOW_X/2, WINDOW_Y/2 + 40)
        win_lose_wait_time = win_lose_wait_time + 1
        if is_mouse_pressed() and win_lose_wait_time > 30:
            row_index = 0
            while row_index < ROWS:
                col_index = 0
                while col_index < COLS:
                    board[row_index][col_index] = 0
                    col_index = col_index + 1
                row_index = row_index + 1

            menu = True
            play = False
            winscreen = False
            losescreen = False
            tiescreen = False
            win_lose_wait_time = 0
            play_time = 0
            is_player_one_turn = True
            player_one_win = False
            player_two_win = False
            tie = False
            win = False
            bot_wait = 0

    if tiescreen:
        draw_text("TIE GAME", WINDOW_X/2, WINDOW_Y/2)
        draw_text("Click to return to menu", WINDOW_X/2, WINDOW_Y/2 + 40)
        win_lose_wait_time = win_lose_wait_time + 1
        if is_mouse_pressed() and win_lose_wait_time > 30:
            row_index = 0
            while row_index < ROWS:
                col_index = 0
                while col_index < COLS:
                    board[row_index][col_index] = 0
                    col_index = col_index + 1
                row_index = row_index + 1

            menu = True
            play = False
            winscreen = False
            losescreen = False
            tiescreen = False
            win_lose_wait_time = 0
            play_time = 0
            is_player_one_turn = True
            player_one_win = False
            player_two_win = False
            tie = False
            win = False
            bot_wait = 0

    if is_key_pressed("q"):
        coding_quit()

    if is_key_pressed("r"):
        player1score = 0
        player2score = 0
        tiescore = 0

start_graphics(main, framerate=60, width=WINDOW_X, height=WINDOW_Y)