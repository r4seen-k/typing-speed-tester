#imports
import curses
from wonderwords import RandomWord
import time
import math
class SpeedCheck:
    def __init__(self) -> None:
        self.showing = self.generateRandText()
        # self.toShow = self.generateRandText()
        self.userEntry = ""
        self.started = False
        self.startTime = time.time()
        self.endTime = time.time()
        self.programLoop = True
        
        curses.wrapper(self.displayText)

    
    def generateRandText(self) -> str:
        text = ""
        while (len(text) < 65):
            text += RandomWord().word()
            text += " "
        
        text = text.replace("-", " ").strip()
            
        return text
    
    def displayText(self, stdscr) -> None:
        curses.start_color()
        curses.init_pair(3, 247, curses.COLOR_BLACK) #normal
        curses.init_pair(2, curses.COLOR_WHITE, curses.COLOR_BLACK) #right
        curses.init_pair(1 , curses.COLOR_RED, curses.COLOR_BLACK) #wrong
        
        stdscr.clear()
        
        stdscr.addstr(0,0, self.showing, curses.color_pair(3))
        stdscr.addstr(1,0,"")
        stdscr.scrollok(False)
        # curses.curs_set(0)
        
        stdscr.refresh()
        
        stdscr.timeout(100)
        # while self.programLoop:
        while True:
            userInput = stdscr.getch()
            
            if (userInput in (curses.KEY_BACKSPACE, 127, 8)):
                self.userEntry = self.userEntry[:-1]
                stdscr.delch(1, len(self.userEntry))
                
            elif (userInput != -1 and (90 >= userInput >= 65 or 97 <= userInput <= 122 or userInput == 32)):
                if (not self.started):
                    self.startTime = time.time()
                    self.started = True
                
                self.userEntry += chr(userInput)
                
                if (len(self.userEntry) == len(self.showing)):
                    self.endTime = time.time()
                    self.programLoop = False
                    stdscr.addstr(2,0, f"WPM: {self.calculateWpm()}")
                
                if (chr(userInput) == self.showing[len(self.userEntry) - 1]):
                    stdscr.addstr(1, len(self.userEntry) - 1, chr(userInput), curses.color_pair(2))                    
                else:
                    stdscr.addstr(1, len(self.userEntry) - 1, chr(userInput), curses.color_pair(1))
                    
                
            stdscr.move(1, len(self.userEntry))
            stdscr.refresh()
            
                
        
    def calculateWpm(self) -> int:
        timeTaken = (self.endTime - self.startTime) / 60    # in mins i think
        wordsTyped = len(self.showing) / 5
        
        return math.floor(wordsTyped / timeTaken)
        
        