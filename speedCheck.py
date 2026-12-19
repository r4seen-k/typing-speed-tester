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
        
        stdscr.clear()
        
        stdscr.addstr(0,0, self.showing, curses.color_pair(3))
        stdscr.addstr(1,0,"")
        stdscr.scrollok(False)
        # curses.curs_set(0)
        
        stdscr.refresh()
        
        stdscr.timeout(100)
        while True:
            userInput = stdscr.getch()
            y,x = curses.getsyx()
            
            if (userInput in (curses.KEY_BACKSPACE, 127, 8)):
                self.userEntry = self.userEntry[:-1]
                stdscr.delch(y, x)
                
            elif (userInput != -1 and (90 >= userInput >= 65 or 97 <= userInput <= 122 or userInput == 32)):
                self.userEntry += chr(userInput)
                
                if (chr(userInput) == self.showing[len(self.userEntry) - 1]):
                    stdscr.addstr(1, len(self.userEntry) - 1, chr(userInput), curses.color_pair(2))                    
                else:
                    stdscr.addstr(1, len(self.userEntry) - 1, chr(userInput), curses.color_pair(1))
                    
                
            stdscr.move(1, len(self.userEntry))
            stdscr.refresh()