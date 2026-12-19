import curses

def main(stdscr):
    stdscr.addstr(0, 0, "hello world this is a test")
    stdscr.move(1, 0)
    stdscr.refresh()
    stdscr.getch()

curses.wrapper(main)