#imports
import curses
from wonderwords import RandomWord
import time
import math
class SpeedCheck:
    def __init__(self, words) -> None:
        self.words = words if words <= 200 else 20
        self.showing = self.generateRandText()
        # self.toShow = self.generateRandText()
        self.userEntry = []
        self.started = False
        self.startTime = time.time()
        self.endTime = time.time()
        self.programLoop = True
        
        curses.wrapper(self.displayText)

    
    def generateRandText(self) -> list[str]:
        text = []
        while (len(text) <= self.words):
            text.append(RandomWord().word().strip().replace("-", ""))
            
        return text
            
    def displayText(self, stdscr) -> None:
        curses.start_color()
        curses.init_pair(3, 247, curses.COLOR_BLACK) #normal
        curses.init_pair(2, curses.COLOR_WHITE, curses.COLOR_BLACK) #right
        curses.init_pair(1 , curses.COLOR_RED, curses.COLOR_BLACK) #wrong
        
        stdscr.clear()
        
        stdscr.addstr(0,0, " ".join(self.showing).strip(), curses.color_pair(3))
        stdscr.addstr(2,0,"")
        stdscr.scrollok(False)
        
        stdscr.refresh()
        
        userEntryWord = ""
        target = " ".join(self.showing)
        while self.programLoop:
            userInput = stdscr.getch()

            if (userInput in (curses.KEY_BACKSPACE, 127, 8)):
                if (userEntryWord or self.userEntry):
                    if (userEntryWord):
                        userEntryWord = userEntryWord[:-1]
                    else:
                        userEntryWord = self.userEntry.pop()   # backspacing over a space

                    col = len(" ".join(self.userEntry + [userEntryWord]))
                    stdscr.delch(1, col)

            elif (userInput != -1 and (90 >= userInput >= 65 or 97 <= userInput <= 122 or userInput == 32)):
                if (not self.started):
                    self.startTime = time.time()
                    self.started = True

                if (not userInput == 32):
                    userEntryWord += chr(userInput)
                else:
                    self.userEntry.append(userEntryWord)
                    userEntryWord = ""

                col = len(" ".join(self.userEntry + [userEntryWord])) - 1   # column of the char just typed

                word = len(self.userEntry)
                index = len(userEntryWord) - 1
                if (userInput == 32 or (word < len(self.showing) and index < len(self.showing[word]) and chr(userInput) == self.showing[word][index])):
                    stdscr.addstr(2, col, chr(userInput), curses.color_pair(2))
                else:
                    stdscr.addstr(2, col, chr(userInput), curses.color_pair(1))
                    
                if ((len(self.showing) - 1 == len(self.userEntry) and userEntryWord == self.showing[-1]) or (len(self.showing) == len(self.userEntry))):
                    self.endTime = time.time()
                    self.programLoop = False
                    self.userEntry.append(userEntryWord)
                    stdscr.addstr(4,0, f"WPM: {self.calculateWpm()}")
                    stdscr.addstr(5,0, f"Accuracy: {self.calculateAccuracy()}%")

            stdscr.move(2, len(" ".join(self.userEntry + [userEntryWord])))
            stdscr.refresh()
            
        stdscr.getch()
                
        
    def calculateWpm(self) -> int:
        timeTaken = (self.endTime - self.startTime) / 60    # in mins i think
        wordsTyped = len(" ".join(self.showing)) / 5
        
        return math.floor(wordsTyped / timeTaken)
        
    def calculateAccuracy(self) -> int:
        charsRightTotal = 0
        
        for index, word in enumerate(self.userEntry):
            for index1, char in enumerate(word):
                if (index1 < len(self.showing[index]) and char == self.showing[index][index1]):
                    charsRightTotal += 1
            
                
        return math.floor(charsRightTotal / len("".join(self.userEntry)) * 100)
        