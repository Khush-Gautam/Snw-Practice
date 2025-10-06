import curses
import random
import time

CHARS = "ANAY"

def matrix(stdscr):
    curses.curs_set(0)  # Hide cursor
    stdscr.nodelay(True)
    sh, sw = stdscr.getmaxyx()

    # Avoid bottom-right crash by reducing 1
    sh -= 1
    sw -= 1

    cols = [0] * sw  # Track y position for each column

    curses.start_color()
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)

    while True:
        stdscr.clear()

        for i in range(sw):
            if random.random() > 0.98:
                cols[i] = 0  # Restart column

            y = cols[i]
            char = random.choice(CHARS)

            if 0 <= y < sh and 0 <= i < sw:
                try:
                    stdscr.addstr(y, i, char, curses.color_pair(1))
                except curses.error:
                    pass

            cols[i] = (y + 1) % sh  # Move down

        stdscr.refresh()
        time.sleep(0.05)

        # Exit on 'q'
        if stdscr.getch() == ord("q"):
            break


if __name__ == "__main__":
    curses.wrapper(matrix)
