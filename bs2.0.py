from pygame.mixer import *
from random import *
from os import *
from codinglib import *
from webbrowser import *
if 1 == 1:
    if 1 == 1:
        if 1 == 1:
            if 1 == 1:
                more_info = False
                menu = True
                info = False
                pressed = True
                playing = False
                start_playing = False
                victory = False
                victory_3 = False
                victory_4 = False
            if 1 == 1:
                # setting variable
                spot = randint(1, 100)
                guess = 0
                times = 0
                times1 = 0
                times2 = 0
                times3 = 0
                times4 = 0
                times5 = 0
                times6 = 0
                times7 = 0
                times8 = 0
                times9 = 0
                times14 = 0
                times10 = 0
                times11 = 0
                times12 = 0
                times13 = 0
                ikoria1 = 3
                guild_themes1 = 2
                lord_of_the_rings1 = 0
                battle1 = 1
                WINDOW_X = 1500
                WINDOW_Y = 1000
                picked = 5
                times15 = 0
            if 1 == 1:
                water = load_image("water.jpg")
                shippy = load_image("stuff (1) (1).jpg")
                battleship_menu_image = load_image("battleship_menu_logo.jpg")
                more_info1 = load_image("circle-info-solid.png")
                menu_image_for_info = load_image("bars-solid(1).png")
                info_image_for_info = load_image("x-solid (1).png")
                battleship_menu_logo_image = load_image("battleship_menu_logo.png")
                play_button = load_image("play.png")
                home_button = load_image("home.png")
                victory_1 = load_image("rotate-right-solid (1).png")
                quit1 = load_image("arrow-right-from-bracket-solid (1).png")
                init()
                sound1 = Sound("sus.mp3")
                # print("This is dedicated to Mr. Schnur, my math teacher, who loved to say bs.")
            if 1 == 1:
                playlist = ["C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Store.mp3",
                            "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Profiles.mp3",
                            "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Packs.mp3",
                            "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Main+Theme.mp3",
                            "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Decks.mp3",
                            "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Confrontation.mp3"]
                lord_of_the_rings = ["C:\\Users\\xande\\Music\\music for coding\\Nazgul Theme - Lord of the Rings_Hobbit.mp3",
                                     "C:\\Users\\xande\\Music\\music for coding\\Necromancer_Sauron Theme - The Hobbit_Lord of the Rings.mp3"]
                battle = ["C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Battle+Theme+1.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Battle+Theme+2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Battle+Theme+3.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Battle+Theme+4.mp3"]
                guild_themes = ["C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Boros+Theme+(R_W).mp3",
                                "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Azorius+Theme+(W_U).mp3",
                                "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Orzhov+Theme+(W_B).mp3",
                                "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Selesnya+Theme+(G_W).mp3",
                                "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Dimir+Theme+(U_B).mp3",
                                "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Golgari+Theme+(B_G).mp3",
                                "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Gruul+Theme+(R_G).mp3",
                                "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Izzet+Theme+(U_R).mp3",
                                "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Rakdos+Theme+(B_R).mp3"]
                ikoria = ["C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Adventures+in+Forgotten+Realms+I+OST.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Adventures+into+Forgotten+Realms+II+OST.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Amonkhet+Remastered+OST.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Crimson+Vow+OST+1+of+2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Crimson+Vow+OST+2+of+2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Dominaria+United+2_2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Dominaria+United+OST+1_2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Ikoria+1.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Ikoria+2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Ikoria+3.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Kaldheim+OST.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+March+of+the+Machines+1_2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+March+of+the+Machines+2_2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Midnight+Hunt+I+OST.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Midnight+Hunt+II+OST.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Phyrexia,+All+will+be+One+1_2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Phyrexia,+All+Will+Be+One+2_2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Streets+of+New+Capenna.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Streets+of+New+Capenna_part1_2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Strixhaven+OST.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Tales+from+Middle+Earth+1_2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+Tales+from+Middle+Earth+2_2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+The+Brothers'+War+1_2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+-+The+Brothers'+War+2_2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Theros+Beyond+Death+1.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Theros+Beyond+Death+2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Throne+of+Eldraine+1.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+Throne+of+Eldraine+2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+War+of+the+Spark+1.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+War+of+the+Spark+2.mp3",
                          "C:\\Users\\xande\\Music\\music for coding\\MTG+Arena+OST+-+War+of+the+Spark+3.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Alchemy+Horizons_+Baldur's+Gate+-+1_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Alchemy+Horizons_+Baldur's+Gate+-+2_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Bloomburrow+-+1_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Bloomburrow+-+2_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Kaladesh+Remastered+Soundtrack+-+1_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Kaladesh+Remastered+Soundtrack+-+2_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Kamigawa+Neon+Dynasty+Soundtrack+-+1_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Kamigawa+Neon+Dynasty+Soundtrack+-+2_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Murders+at+Karlov+Manor+-+1_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Murders+at+Karlov+Manor+-+2_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Outlaws+of+Thunder+Junction+-+1_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Outlaws+of+Thunder+Junction+-+2_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+The+Lost+Caverns+of+Ixalan+-+1_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+The+Lost+Caverns+of+Ixalan+-+2_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Zendikar+Rising+Soundtrack+-+1_2.mp3",
                          "C:\\Users\\xande\\Music\\newest_mtg_music\\MTGA+OST+-+Zendikar+Rising+Soundtrack+-+2_2.mp3"]
                victory_2 = Sound("American-Battleship-New-Jersey-USS-IOWA-Class-Battle-ship-16inch-guns-firing.mp3")
                victory_5 = Sound("American-Battleship-New-Jersey-USS-IOWA-Class-Battle-ship-16inch-guns-firing.mp3")
                victory_6 = Sound("American-Battleship-New-Jersey-USS-IOWA-Class-Battle-ship-16inch-guns-firing.mp3")
                num = []
                board = []
                playlist2 = [lord_of_the_rings,
                             battle,
                             guild_themes,
                             ikoria]
    # stuff

    def main():
        if 1 == 1:
            if 1 == 1:
                x = mouse_x()
                y = mouse_y()
                # mouse cords
            if 1 == 1:
                global menu, info, playing, times, times1, times2, times3, times4, times5, times6, times7, times8, times9, times10, times11, times14, times15, WINDOW_Y, WINDOW_X, start_playing, spot, guess, victory, more_info, times12, pressed, picked, victory_3, victory_4
                clear()
            if is_key_pressed("m") or not music.get_busy() or is_key_pressed("1") or is_key_pressed("2") or is_key_pressed("3") or is_key_pressed("4"):
                music.unload()
                if 1 == 1:
                    if menu:
                        init()
                        music.load(playlist[randint(0, len(playlist) - 1)])
                        music.play(-1)
                        Sound.stop(victory_2)
                        Sound.stop(victory_5)
                        Sound.stop(victory_6)
                    if playing or is_key_pressed("1") and playing or is_key_pressed("2") and playing or is_key_pressed("3") and playing or is_key_pressed("4") and playing:
                        if is_key_pressed("m") or not get_busy():
                            picked = randint(0, len(playlist2)-1)
                        if picked == 0 or is_key_pressed("1"):
                            init()
                            music.load(lord_of_the_rings[randint(0, len(lord_of_the_rings)-1)])
                            music.play()
                        if picked == 1 or is_key_pressed("2"):
                            init()
                            music.load(battle[randint(0, len(battle)-1)])
                            music.play()
                        if picked == 2 or is_key_pressed("3"):
                            init()
                            music.load(guild_themes[randint(0, len(guild_themes)-1)])
                            music.play()
                        if picked == 3 or is_key_pressed("4"):
                            init()
                            music.load(ikoria[randint(0, len(ikoria)-1)])
                            music.play()
            if menu and not info:
                if 1 == 1:
                    if 1 == 1:
                        # drawing the menu
                        draw_image(battleship_menu_image, 0, 0)
                        draw_image(menu_image_for_info, WINDOW_X - 64, 0)
                        draw_image(battleship_menu_logo_image, WINDOW_X / 2, WINDOW_Y / 4, 1024 / 2, 416 / 2)
                        draw_image(play_button, WINDOW_X / 2, WINDOW_Y / 2, 364 / 2, 82 / 2)
                        draw_image(quit1, WINDOW_X - 64, 128)
                        WINDOW_X = 1500
                        WINDOW_Y = 1000
                    if is_mouse_pressed() and WINDOW_X - 64 <= x <= WINDOW_X and 0 <= y <= 64 and times1 > 10:
                        info = True
                        times1 = 0
                    times1 += 1
                    if is_mouse_pressed() and (WINDOW_X / 2 - 364 / 2) < mouse_x() < (WINDOW_X / 2 + 364 / 2) and (
                            -82 + WINDOW_Y) / 2 < mouse_y() < (82 + WINDOW_Y) / 2 and times8 > 10:
                        times8 = 0
                        start_playing = True
                        menu = False
                        music.unload()
                    times8 += 1
                    if is_mouse_pressed() and WINDOW_X - 64 <= x <= WINDOW_X and 128 <= y <= 192 and times6 > 10:
                        times6 = 0
                        coding_quit()
                    times6 += 1
            if info and not more_info:
                if 1 == 1:
                    if 1 == 1:
                        draw_image(more_info1, WINDOW_X - 64, 256)
                        draw_image(info_image_for_info, WINDOW_X - 64, 0)
                        draw_image(quit1, WINDOW_X - 64, 128)
                        WINDOW_X = 1500
                        WINDOW_Y = 1000
                    if is_mouse_pressed() and WINDOW_X - 64 <= x <= WINDOW_X and 0 <= y <= 76 and times > 10:
                        info = False
                        times = 0
                    times += 1
                    if is_mouse_pressed() and WINDOW_X - 64 <= x <= WINDOW_X and 128 <= y <= 192 and times5 > 10:
                        times5 = 0
                        coding_quit()
                    times5 += 1
                    if is_mouse_pressed() and WINDOW_X - 64 <= x <= WINDOW_X and 256 <= y <= 320 and times10 > 10:
                        times = 0
                        times1 = 0
                        times2 = 0
                        times3 = 0
                        times4 = 0
                        times5 = 0
                        times6 = 0
                        times7 = 0
                        times8 = 0
                        times9 = 0
                        times10 = 0
                        times11 = 0
                        times12 = 0
                        more_info = True
                    if 1 == 1:
                        times10 += 1
                        set_font_size(15)
                        set_font("Space Cruiser")
                        draw_text("Press n then 1 to play World War I Documentary", WINDOW_X/5, 400)
                        draw_text("Press 2 n then to play how to make Antimatter Bomb for Cavemen", WINDOW_X/5, 450)
                        draw_text("Press 3 n then to play how to make Nukes for Cavemen", WINDOW_X/5, 500)
                        draw_text("Press 4 n then to play how to make Computers for Cavemen", WINDOW_X/5, 550)
                        draw_text("Press 5 n then to play how to make Nuclear Reactors for Cavemen", WINDOW_X/5, 600)
                        draw_text("Press 6 to open MTGA", WINDOW_X/5, 650)
                        draw_text("Press 7 to open Minecraft Java Launcher", WINDOW_X/5, 700)
                        draw_text("Press 8 to play Cookie Clicker", WINDOW_X/5, 750)
                        draw_text("Press n then 9 to play all videos at once.", WINDOW_X/5, 800)
                        draw_text("When you press 6-8, the game will go to the main menu.", WINDOW_X/5, 850)
                        set_font("papyrus")
                    if 1 == 1:
                        if is_key_pressed("n"):
                            pressed = False
                            # to be able to activate
                        if not pressed and is_key_pressed("1"):
                            pressed = True
                            open_new_tab("C:\\Users\\xande\\Videos\\WinX YouTube Downloader\\World War One (ALL PARTS).mp4")
                        if not pressed and is_key_pressed("2"):
                            pressed = True
                            open_new_tab("C:\\Users\\xande\\Videos\\WinX YouTube Downloader\\Antimatter Bombs for Cavemen in 60 seconds #science #shorts.mp4")
                        if not pressed and is_key_pressed("3"):
                            pressed = True
                            open_new_tab("C:\\Users\\xande\\Videos\\WinX YouTube Downloader\\Nukes for cavemen in 60 seconds #science #nuke.mp4")
                        if not pressed and is_key_pressed("4"):
                            pressed = True
                            open_new_tab("C:\\Users\\xande\\Videos\\WinX YouTube Downloader\\Quantum Computers for cavemen in 60 seconds #quantum #computer.mp4")
                        if not pressed and is_key_pressed("5"):
                            pressed = True
                            open_new_tab("C:\\Users\\xande\\Videos\\WinX YouTube Downloader\\Nuclear reactors for cavemen in 60 seconds #fusion #nuclear.mp4")
                        if is_key_pressed("6"):
                            open("C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\MTG Arena\\MTG Arena.lnk")
                            info = False
                        if is_key_pressed("7"):
                            open("minecraft.exe")
                            info = False
                        if is_key_pressed("8"):
                            open_new_tab("C:\\Users\\xande\\Downloads\\cookieclicker-gh-pages\\cookieclicker-gh-pages\\index.html")
                            info = False
                        if is_key_pressed("9") and not pressed:
                            open_new_tab("C:\\Users\\xande\\Videos\\WinX YouTube Downloader\\World War One (ALL PARTS).mp4")
                            open_new_tab("C:\\Users\\xande\\Videos\\WinX YouTube Downloader\\Antimatter Bombs for Cavemen in 60 seconds #science #shorts.mp4")
                            open_new_tab("C:\\Users\\xande\\Videos\\WinX YouTube Downloader\\Nukes for cavemen in 60 seconds #science #nuke.mp4")
                            open_new_tab("C:\\Users\\xande\\Videos\\WinX YouTube Downloader\\Quantum Computers for cavemen in 60 seconds #quantum #computer.mp4")
                            open_new_tab("C:\\Users\\xande\\Videos\\WinX YouTube Downloader\\Nuclear reactors for cavemen in 60 seconds #fusion #nuclear.mp4")
                            pressed = True
                        if is_key_pressed("c"):
                            for bse in range(1, 1000):
                                # exceptions
                                try:
                                    pass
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
            if more_info:
                if 1 == 1:
                    draw_image(info_image_for_info, WINDOW_X - 64, 0)
                    draw_image(quit1, WINDOW_X - 64, 128)
                    set_font_size(25)
                    set_font("Space Cruiser")
                    draw_text("This is a code for Battleship", WINDOW_X/5, 50)
                    draw_text("It is a touch screen interface", WINDOW_X/5, 100)
                    set_font("papyrus")
                    if 1 == 1:
                        if is_mouse_pressed() and WINDOW_X - 64 <= x <= WINDOW_X and 0 <= y <= 76 and times11 > 10:
                            more_info = False
                            times11 = 0
                        elif is_mouse_pressed() and WINDOW_X - 64 <= x <= WINDOW_X and 128 <= y <= 192 and times12 > 10:
                            times12 = 0
                            coding_quit()
                        elif is_mouse_pressed() or 1 == 1:
                            Sound.play(sound1)

                        times11 += 1
                        times12 += 1
                        # start playing process
            if start_playing:
                if 1 == 1:
                    for i in range(0, 10):
                        board.append(["0"] * 10)
                        playing = False
                    for row in board:
                        " ".join(row)
                        playing = False
                    spot = randint(1, 100)
                    num.clear()
                    for gh in range(0, 100):
                        num.append(gh)
                        playing = False
                    playing = True
                    music.unload()
                    start_playing = False
                    print(spot)
                    # cpu choosing the spot that the person is guessing.
            if playing and not info:
                if 1 == 1:
                    if 1 == 1:
                        draw_image(water, 0, 0)
                        set_font_size(20)
                        set_font("papyrus")
                        draw_image(menu_image_for_info, WINDOW_X - 64, 0)
                        draw_image(home_button, WINDOW_X - 64, 64)
                        draw_image(quit1, WINDOW_X - 64, 128)
                    if 1 == 1:
                        WINDOW_X = 1500
                        WINDOW_Y = 1000
                    # boards
                    if 1 == 1:
                        # draw your board v line
                        if 1 == 1:
                            draw_line(50, WINDOW_Y/4, 50, WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_X/15, WINDOW_Y/4, WINDOW_X/15, WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_X/10, WINDOW_Y/4, WINDOW_X/10, WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_Y/5, WINDOW_Y/4, WINDOW_Y/5, WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_Y/4, WINDOW_Y/4, WINDOW_Y/4, WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_X/5, WINDOW_Y/4, WINDOW_X/5, WINDOW_Y - WINDOW_Y/5)
                            draw_line((WINDOW_X/5)+50, WINDOW_Y/4, (WINDOW_X/5)+50, WINDOW_Y - WINDOW_Y/5)
                            draw_line((WINDOW_Y/2)-100, WINDOW_Y/4, (WINDOW_Y/2)-100, WINDOW_Y - WINDOW_Y/5)
                            draw_line((WINDOW_Y/2)-50, WINDOW_Y/4, (WINDOW_Y/2)-50, WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_X/3, WINDOW_Y/4, WINDOW_X/3, WINDOW_Y - WINDOW_Y/5)
                            draw_line((WINDOW_X/3)+50, WINDOW_Y/4, (WINDOW_X/3)+50, WINDOW_Y - WINDOW_Y/5)
                        # draw op board v line
                        if 1 == 1:
                            draw_line(7*WINDOW_Y/10, WINDOW_Y/4, 7*WINDOW_Y/10, WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_X/2, WINDOW_Y/4, WINDOW_X/2, WINDOW_Y - WINDOW_Y/5)
                            draw_line(8*WINDOW_Y/10, WINDOW_Y/4, 8*WINDOW_Y/10, WINDOW_Y - WINDOW_Y/5)
                            draw_line(4*(WINDOW_Y/5)+50, WINDOW_Y/4, 4*(WINDOW_Y/5)+50, WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_Y-(WINDOW_Y/10), WINDOW_Y/4, WINDOW_Y-(WINDOW_Y/10), WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_Y-(WINDOW_Y/10)+50, WINDOW_Y/4, WINDOW_Y-(WINDOW_Y/10)+50, WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_Y, WINDOW_Y/4, WINDOW_Y, WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_Y + 50, WINDOW_Y/4, WINDOW_Y + 50, WINDOW_Y - WINDOW_Y/5)
                            draw_line(11*WINDOW_Y/10, WINDOW_Y/4, 11*WINDOW_Y/10, WINDOW_Y - WINDOW_Y/5)
                            draw_line(WINDOW_Y + WINDOW_X/10, WINDOW_Y/4, WINDOW_Y + WINDOW_X/10, WINDOW_Y - WINDOW_Y/5)
                            draw_line((4/5)*WINDOW_X, WINDOW_Y/4, (4/5)*WINDOW_X, WINDOW_Y - WINDOW_Y/5)
                        # draw your board h lines
                        if 1 == 1:
                            draw_line(0, WINDOW_X/5, (WINDOW_Y/2)+50, WINDOW_X/5)
                            draw_line(0, (WINDOW_X/5)+50, (WINDOW_Y/2)+50, (WINDOW_X/5)+50)
                            draw_line(0, 2*(WINDOW_Y/5), (WINDOW_Y/2)+50, 2*(WINDOW_Y/5))
                            draw_line(0, (WINDOW_Y/2)-50, (WINDOW_Y/2)+50, (WINDOW_Y/2)-50)
                            draw_line(0, WINDOW_Y/2, (WINDOW_Y/2)+50, WINDOW_Y/2)
                            draw_line(0, (WINDOW_Y/2)+50, (WINDOW_Y/2)+50, (WINDOW_Y/2)+50)
                            draw_line(0, 6*WINDOW_Y/10, (WINDOW_Y/2)+50, 6*WINDOW_Y/10)
                            draw_line(0, (WINDOW_X/2)-(WINDOW_Y/10), (WINDOW_Y/2)+50, (WINDOW_X/2)-(WINDOW_Y/10))
                            draw_line(0, 7*WINDOW_Y/10, (WINDOW_Y/2)+50, 7*WINDOW_Y/10)
                            draw_line(0, WINDOW_X/2, (WINDOW_Y/2)+50, WINDOW_X/2)
                            draw_line(0, 8*WINDOW_Y/10, (WINDOW_Y/2)+50, 8*WINDOW_Y/10)
                        # draw op board h lines
                        if 1 == 1:
                            draw_line((WINDOW_X/2)-(WINDOW_Y/10), WINDOW_X/5, (4/5)*WINDOW_X, WINDOW_X/5)
                            draw_line((WINDOW_X/2)-(WINDOW_Y/10), (WINDOW_X/5)+50, (4/5)*WINDOW_X, (WINDOW_X/5)+50)
                            draw_line((WINDOW_X/2)-(WINDOW_Y/10), 2*(WINDOW_Y/5), (4/5)*WINDOW_X, 2*(WINDOW_Y/5))
                            draw_line((WINDOW_X/2)-(WINDOW_Y/10), (WINDOW_Y/2)-50, (4/5)*WINDOW_X, (WINDOW_Y/2)-50)
                            draw_line((WINDOW_X/2)-(WINDOW_Y/10), WINDOW_Y/2, (4/5)*WINDOW_X, WINDOW_Y/2)
                            draw_line((WINDOW_X/2)-(WINDOW_Y/10), (WINDOW_Y/2)+50, (4/5)*WINDOW_X, (WINDOW_Y/2)+50)
                            draw_line((WINDOW_X/2)-(WINDOW_Y/10), 6*WINDOW_Y/10, (4/5)*WINDOW_X, 6*WINDOW_Y/10)
                            draw_line((WINDOW_X/2)-(WINDOW_Y/10), (WINDOW_X/2)-(WINDOW_Y/10), (4/5)*WINDOW_X, (WINDOW_X/2)-(WINDOW_Y/10))
                            draw_line((WINDOW_X/2)-(WINDOW_Y/10), 7*WINDOW_Y/10, (4/5)*WINDOW_X, 7*WINDOW_Y/10)
                            draw_line((WINDOW_X/2)-(WINDOW_Y/10), WINDOW_X/2, (4/5)*WINDOW_X, WINDOW_X/2)
                            draw_line((WINDOW_X/2)-(WINDOW_Y/10), 8*WINDOW_Y/10, (4/5)*WINDOW_X, 8*WINDOW_Y/10)
                        # draw your #
                        if 1 == 1:
                            draw_text("1", 60, 290)
                            draw_text("2", 110, 290)
                            draw_text("3", 160, 290)
                            draw_text("4", 210, 290)
                            draw_text("5", 260, 290)
                            draw_text("6", 310, 290)
                            draw_text("7", 360, 290)
                            draw_text("8", 410, 290)
                            draw_text("9", 460, 290)
                            draw_text("10", 502, 290)
                        # draw op #
                        if 1 == 1:
                            draw_text("1", 710, 290)
                            draw_text("2", 760, 290)
                            draw_text("3", 810, 290)
                            draw_text("4", 860, 290)
                            draw_text("5", 910, 290)
                            draw_text("6", 960, 290)
                            draw_text("7", 1010, 290)
                            draw_text("8", 1060, 290)
                            draw_text("9", 1110, 290)
                            draw_text("10", 1152, 290)
                        # draw your letters
                        if 1 == 1:
                            draw_text("A", 10, 335)
                            draw_text("B", 10, 385)
                            draw_text("C", 10, 435)
                            draw_text("D", 10, 485)
                            draw_text("E", 10, 535)
                            draw_text("F", 10, 585)
                            draw_text("G", 10, 635)
                            draw_text("H", 10, 685)
                            draw_text("I", 17, 735)
                            draw_text("J", 10, 785)
                        # draw op letters
                        if 1 == 1:
                            draw_text("A", 660, 335)
                            draw_text("B", 660, 385)
                            draw_text("C", 660, 435)
                            draw_text("D", 660, 485)
                            draw_text("E", 660, 535)
                            draw_text("F", 660, 585)
                            draw_text("G", 660, 635)
                            draw_text("H", 660, 685)
                            draw_text("I", 667, 735)
                            draw_text("J", 660, 785)
                        # text
                        if 1 == 1:
                            draw_text("Your Board", WINDOW_Y/5, WINDOW_X/10)
                            draw_text("AI's Board", (WINDOW_X/2)+(WINDOW_Y/10), WINDOW_X/10)
                    if 1 == 1:
                        set_fill_color(0, 0, 0)
                        draw_rectangle(0, 0, 600, WINDOW_Y)
                    if is_mouse_pressed() and WINDOW_X - 64 <= x <= WINDOW_X and 0 <= y <= 64 and times2 > 10:
                        info = True
                        times2 = 0
                    times2 += 1
                    # mouse controls
                    if is_mouse_pressed() and WINDOW_X - 64 <= x <= WINDOW_X and 64 <= y <= 128 and times3 > 10:
                        times3 = 0
                        playing = False
                        menu = True
                        music.unload()
                        WINDOW_X = 1500
                        WINDOW_Y = 1000
                    times3 += 1
                    if is_mouse_pressed() and WINDOW_X - 64 <= x <= WINDOW_X and 128 <= y <= 192 and times4 > 10:
                        times4 = 0
                        coding_quit()
                    times4 += 1
                    # draw_text(str(mouse_x())+", "+str(mouse_y()), 1000, 500)
                    if 1 == 1:
                        if is_mouse_pressed() and 7*WINDOW_Y/10 <= x <= WINDOW_X/2 and 3*WINDOW_Y/10 <= y <= 350:
                            guess = 1

                        elif is_mouse_pressed() and 750 <= x <= 800 and 3*WINDOW_Y/10 <= y <= 350:
                            guess = 2

                        elif is_mouse_pressed() and 800 <= x <= 850 and 300 <= y <= 350:
                            guess = 3

                        elif is_mouse_pressed() and 850 <= x <= 900 and 300 <= y <= 350:
                            guess = 4

                        elif is_mouse_pressed() and 900 <= x <= 950 and 300 <= y <= 350:
                            guess = 5

                        elif is_mouse_pressed() and 950 <= x <= WINDOW_Y and 300 <= y <= 350:
                            guess = 6

                        elif is_mouse_pressed() and WINDOW_Y <= x <= 1050 and 300 <= y <= 350:
                            guess = 7

                        elif is_mouse_pressed() and 1050 <= x <= 1100 and 300 <= y <= 350:
                            guess = 8

                        elif is_mouse_pressed() and 1100 <= x <= 1150 and 300 <= y <= 350:
                            guess = 9

                        elif is_mouse_pressed() and 1150 <= x <= 1200 and 300 <= y <= 350:
                            guess = 10

                        elif is_mouse_pressed() and 700 <= x <= 750 and 350 <= y <= 400:
                            guess = 11

                        elif is_mouse_pressed() and 750 <= x <= 800 and 350 <= y <= 400:
                            guess = 12

                        elif is_mouse_pressed() and 800 <= x <= 850 and 350 <= y <= 400:
                            guess = 13

                        elif is_mouse_pressed() and 850 <= x <= 900 and 350 <= y <= 400:
                            guess = 14

                        elif is_mouse_pressed() and 900 <= x <= 950 and 350 <= y <= 400:
                            guess = 15

                        elif is_mouse_pressed() and 950 <= x <= 1000 and 350 <= y <= 400:
                            guess = 16

                        elif is_mouse_pressed() and 1000 <= x <= 1050 and 350 <= y <= 400:
                            guess = 17

                        elif is_mouse_pressed() and 1050 <= x <= 1100 and 350 <= y <= 400:
                            guess = 18

                        elif is_mouse_pressed() and 1100 <= x <= 1150 and 350 <= y <= 400:
                            guess = 19

                        elif is_mouse_pressed() and 1150 <= x <= 1200 and 350 <= y <= 400:
                            guess = 20

                        elif is_mouse_pressed() and 700 <= x <= 750 and 400 <= y <= 450:
                            guess = 21

                        elif is_mouse_pressed() and 750 <= x <= 800 and 400 <= y <= 450:
                            guess = 22

                        elif is_mouse_pressed() and 800 <= x <= 850 and 400 <= y <= 450:
                            guess = 23

                        elif is_mouse_pressed() and 850 <= x <= 900 and 400 <= y <= 450:
                            guess = 24

                        elif is_mouse_pressed() and 900 <= x <= 950 and 400 <= y <= 450:
                            guess = 25

                        elif is_mouse_pressed() and 950 <= x <= 1000 and 400 <= y <= 450:
                            guess = 26

                        elif is_mouse_pressed() and 1000 <= x <= 1050 and 400 <= y <= 450:
                            guess = 27

                        elif is_mouse_pressed() and 1050 <= x <= 1100 and 400 <= y <= 450:
                            guess = 28

                        elif is_mouse_pressed() and 1100 <= x <= 1150 and 400 <= y <= 450:
                            guess = 29

                        elif is_mouse_pressed() and 1150 <= x <= 1200 and 400 <= y <= 450:
                            guess = 30

                        elif is_mouse_pressed() and 700 <= x <= 750 and 450 <= y <= 500:
                            guess = 31

                        elif is_mouse_pressed() and 750 <= x <= 800 and 450 <= y <= 500:
                            guess = 32

                        elif is_mouse_pressed() and 800 <= x <= 850 and 450 <= y <= 500:
                            guess = 33

                        elif is_mouse_pressed() and 850 <= x <= 900 and 450 <= y <= 500:
                            guess = 34

                        elif is_mouse_pressed() and 900 <= x <= 950 and 450 <= y <= 500:
                            guess = 35

                        elif is_mouse_pressed() and 950 <= x <= 1000 and 450 <= y <= 500:
                            guess = 36

                        elif is_mouse_pressed() and 1000 <= x <= 1050 and 450 <= y <= 500:
                            guess = 37

                        elif is_mouse_pressed() and 1050 <= x <= 1100 and 450 <= y <= 500:
                            guess = 38

                        elif is_mouse_pressed() and 1100 <= x <= 1150 and 450 <= y <= 500:
                            guess = 39

                        elif is_mouse_pressed() and 1150 <= x <= 1200 and 450 <= y <= 500:
                            guess = 40

                        elif is_mouse_pressed() and 700 <= x <= 750 and 500 <= y <= 550:
                            guess = 41

                        elif is_mouse_pressed() and 750 <= x <= 800 and 500 <= y <= 550:
                            guess = 42

                        elif is_mouse_pressed() and 800 <= x <= 850 and 500 <= y <= 550:
                            guess = 43

                        elif is_mouse_pressed() and 850 <= x <= 900 and 500 <= y <= 550:
                            guess = 44

                        elif is_mouse_pressed() and 900 <= x <= 950 and 500 <= y <= 550:
                            guess = 45

                        elif is_mouse_pressed() and 950 <= x <= 1000 and 500 <= y <= 550:
                            guess = 46

                        elif is_mouse_pressed() and 1000 <= x <= 1050 and 500 <= y <= 550:
                            guess = 47

                        elif is_mouse_pressed() and 1050 <= x <= 1100 and 500 <= y <= 550:
                            guess = 48

                        elif is_mouse_pressed() and 1100 <= x <= 1150 and 500 <= y <= 550:
                            guess = 49

                        elif is_mouse_pressed() and 1150 <= x <= 1200 and 500 <= y <= 550:
                            guess = 50

                        elif is_mouse_pressed() and 700 <= x <= 750 and 550 <= y <= 600:
                            guess = 51

                        elif is_mouse_pressed() and 750 <= x <= 800 and 550 <= y <= 600:
                            guess = 52

                        elif is_mouse_pressed() and 800 <= x <= 850 and 550 <= y <= 600:
                            guess = 53

                        elif is_mouse_pressed() and 850 <= x <= 900 and 550 <= y <= 600:
                            guess = 54

                        elif is_mouse_pressed() and 900 <= x <= 950 and 550 <= y <= 600:
                            guess = 55

                        elif is_mouse_pressed() and 950 <= x <= 1000 and 550 <= y <= 600:
                            guess = 56

                        elif is_mouse_pressed() and 1000 <= x <= 1050 and 550 <= y <= 600:
                            guess = 57

                        elif is_mouse_pressed() and 1050 <= x <= 1100 and 550 <= y <= 600:
                            guess = 58

                        elif is_mouse_pressed() and 1100 <= x <= 1150 and 550 <= y <= 600:
                            guess = 59

                        elif is_mouse_pressed() and 1150 <= x <= 1200 and 550 <= y <= 600:
                            guess = 60

                        elif is_mouse_pressed() and 700 <= x <= 750 and 600 <= y <= 650:
                            guess = 61

                        elif is_mouse_pressed() and 750 <= x <= 800 and 600 <= y <= 650:
                            guess = 62

                        elif is_mouse_pressed() and 800 <= x <= 850 and 600 <= y <= 650:
                            guess = 63

                        elif is_mouse_pressed() and 850 <= x <= 900 and 600 <= y <= 650:
                            guess = 64

                        elif is_mouse_pressed() and 900 <= x <= 950 and 600 <= y <= 650:
                            guess = 65

                        elif is_mouse_pressed() and 950 <= x <= 1000 and 600 <= y <= 650:
                            guess = 66

                        elif is_mouse_pressed() and 1000 <= x <= 1050 and 600 <= y <= 650:
                            guess = 67

                        elif is_mouse_pressed() and 1050 <= x <= 1100 and 600 <= y <= 650:
                            guess = 68

                        elif is_mouse_pressed() and 1100 <= x <= 1150 and 600 <= y <= 650:
                            guess = 69

                        elif is_mouse_pressed() and 1150 <= x <= 1200 and 600 <= y <= 650:
                            guess = 70

                        elif is_mouse_pressed() and 700 <= x <= 750 and 650 <= y <= 700:
                            guess = 71

                        elif is_mouse_pressed() and 750 <= x <= 800 and 650 <= y <= 700:
                            guess = 72

                        elif is_mouse_pressed() and 800 <= x <= 850 and 650 <= y <= 700:
                            guess = 73

                        elif is_mouse_pressed() and 850 <= x <= 900 and 650 <= y <= 700:
                            guess = 74

                        elif is_mouse_pressed() and 900 <= x <= 950 and 650 <= y <= 700:
                            guess = 75

                        elif is_mouse_pressed() and 950 <= x <= 1000 and 650 <= y <= 700:
                            guess = 76

                        elif is_mouse_pressed() and 1000 <= x <= 1050 and 650 <= y <= 700:
                            guess = 77

                        elif is_mouse_pressed() and 1050 <= x <= 1100 and 650 <= y <= 700:
                            guess = 78

                        elif is_mouse_pressed() and 1100 <= x <= 1150 and 650 <= y <= 700:
                            guess = 79

                        elif is_mouse_pressed() and 1150 <= x <= 1200 and 650 <= y <= 700:
                            guess = 80

                        elif is_mouse_pressed() and 700 <= x <= 750 and 700 <= y <= 750:
                            guess = 81

                        elif is_mouse_pressed() and 750 <= x <= 800 and 700 <= y <= 750:
                            guess = 82

                        elif is_mouse_pressed() and 800 <= x <= 850 and 700 <= y <= 750:
                            guess = 83

                        elif is_mouse_pressed() and 850 <= x <= 900 and 700 <= y <= 750:
                            guess = 84

                        elif is_mouse_pressed() and 900 <= x <= 950 and 700 <= y <= 750:
                            guess = 85

                        elif is_mouse_pressed() and 950 <= x <= 1000 and 700 <= y <= 750:
                            guess = 86

                        elif is_mouse_pressed() and 1000 <= x <= 1050 and 700 <= y <= 750:
                            guess = 87

                        elif is_mouse_pressed() and 1050 <= x <= 1100 and 700 <= y <= 750:
                            guess = 88

                        elif is_mouse_pressed() and 1100 <= x <= 1150 and 700 <= y <= 750:
                            guess = 89

                        elif is_mouse_pressed() and 1150 <= x <= 1200 and 700 <= y <= 750:
                            guess = 90

                        elif is_mouse_pressed() and 700 <= x <= 750 and 750 <= y <= 800:
                            guess = 91

                        elif is_mouse_pressed() and 750 <= x <= 800 and 750 <= y <= 800:
                            guess = 92

                        elif is_mouse_pressed() and 800 <= x <= 850 and 750 <= y <= 800:
                            guess = 93

                        elif is_mouse_pressed() and 850 <= x <= 900 and 750 <= y <= 800:
                            guess = 94

                        elif is_mouse_pressed() and 900 <= x <= 950 and 750 <= y <= 800:
                            guess = 95

                        elif is_mouse_pressed() and 950 <= x <= 1000 and 750 <= y <= 800:
                            guess = 96

                        elif is_mouse_pressed() and 1000 <= x <= 1050 and 750 <= y <= 800:
                            guess = 97

                        elif is_mouse_pressed() and 1050 <= x <= 1100 and 750 <= y <= 800:
                            guess = 98

                        elif is_mouse_pressed() and 1100 <= x <= 1150 and 750 <= y <= 800:
                            guess = 99

                        elif is_mouse_pressed() and 1150 <= x <= 1200 and 750 <= y <= 800:
                            guess = 100
                    if guess in num:
                        num.remove(guess)
                        if guess == spot:
                            guess = 0
                            victory = True
                    # battleship sounds
                    if victory_4:
                        Sound.play(victory_6, fade_ms=2000)
                    if victory_3:
                        Sound.play(victory_5, fade_ms=2000)
                        times14 += 1
                        if times14 > 50:
                            victory_4 = True
                    if victory:
                        Sound.play(victory_2, fade_ms=2000)
                        clear()
                        draw_image(shippy, 0, 0)
                        set_font_size(40)
                        set_stroke_color(1, 1, 1)
                        # sets font
                        set_font("Space Cruiser")
                        draw_text("Victory", 1.09*WINDOW_X/3, WINDOW_Y/2)
                        set_font("papyrus")
                        set_font_size(20)
                        set_stroke_color(0, 0, 0)
                        draw_image(victory_1, WINDOW_X/2, 3*WINDOW_Y/4, 125, 125)
                        if is_mouse_pressed() and (WINDOW_X/2 - 125) <= x <= 875 and ((3*WINDOW_Y)/4) - 125 <= y <= 875 and times9 > 10:
                            times9 = False
                            playing = False
                            victory = False
                            menu = True
                            victory_3 = False
                            victory_4 = False
                            music.unload()
                            print("You won")
                            print("guess")
                            print(guess)
                            print("spot")
                            print(spot)
                            times9 = 0
                            Sound.stop(victory_2)
                            Sound.stop(victory_5)
                            Sound.stop(victory_6)
                            # stops the battleship main battery sounds
                            times14 = 0
                            times15 = 0
                        times9 += 1
                        times15 += 1
                        if times15 > 40 and victory:
                            victory_3 = True
            if is_key_pressed("q"):
                coding_quit()
                # quits the program
                WINDOW_X = 1500
                WINDOW_Y = 1000
            if 1 == 1:
                pass
                #  draw_text(str(music.get_busy())-"False", WINDOW_X/2, 50)
    if 1 == 1:
        start_graphics(draw_func=main, title="my bs program", width=WINDOW_X, height=WINDOW_Y, framerate=40, frames=1)
        #
