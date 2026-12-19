#imports
import curses
from wonderwords import RandomWord

class SpeedCheck:
    def __init__(self, time) -> None:
        self.time = time
        self.showing = self.generateRandText()
        self.toShow = self.generateRandText()
        self.userEntry = ""
        curses.wrapper(self.displayText)

    
    def generateRandText(self) -> str:
        text = ""
        while (len(text) < 65):
            text += RandomWord().word()
            text += " "
        
        text = text.replace("-", " ")
            
        return text
    
    def displayText(self, stdscr) -> None:
        curses.start_color()
        curses.init_pair(3, 250, curses.COLOR_BLACK) #normal
        curses.init_pair(2, curses.COLOR_WHITE, curses.COLOR_BLACK) #right
        curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK) #wrong
        
        stdscr.addstr(0,0, self.showing, curses.color_pair(3))
        stdscr.addstr(1,0,"")
        stdscr.refresh()
        
        stdscr.timeout(100)
        while True:
            input = stdscr.getch()
            y, x = curses.getsyx()
        
            if (input != -1):
                if (input == curses.KEY_BACKSPACE):
                    self.userEntry = self.userEntry[:-1]
                
                else:
                    self.userEntry += chr(input)
                
                    if (chr(input) == self.showing[len(self.userEntry) - 1]):
                        stdscr.addstr(1, x, chr(input), curses.color_pair(2))                    
                    else:
                        stdscr.addstr(1, x, chr(input), curses.color_pair(1))