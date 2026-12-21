#imports
import curses
from wonderwords import RandomWord
import time
import math

from speedCheckDb import SpeedCheckDb

class SpeedCheck:
    def __init__(self, words, mode) -> None:
        self.mode = mode
        self.words = words if  0 < words <= 40 else 12
        self.showing = self.generateRandText()
        # self.toShow = self.generateRandText()
        self.userEntry = []
        self.started = False
        self.startTime = time.time()
        self.endTime = time.time()
        self.programLoop = True
        
        self.speedCheckDb = SpeedCheckDb()
        
        curses.wrapper(self.displayText)    
    
    def generateRandText(self) -> list[str]:
        modeValues = {"easy": (2, 5), "medium": (5, 8), "hard": (8, 20)}
        
        text = []
        while (len(text) < self.words):
            text.append(RandomWord().word(
                word_min_length=modeValues[self.mode][0],
                word_max_length=modeValues[self.mode][1]).strip().replace("-", "")
            )
            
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
                    stdscr.delch(2, col)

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
                    
                    wpm = self.calculateWpm()
                    accuracy = self.calculateAccuracy()
                    
                    stdscr.addstr(4,0, f"Raw WPM: {wpm[0]}")
                    stdscr.addstr(5,0, f"Net WPM: {wpm[1]}")
                    stdscr.addstr(6,0, f"Accuracy: {accuracy}%")

            stdscr.move(2, len(" ".join(self.userEntry + [userEntryWord])))
            stdscr.refresh()
        
        oldMax = self.speedCheckDb.calculateStats()[0]        
        self.speedCheckDb.create(self.words, wpm[0], wpm[1], accuracy, self.mode)  
        
        if (not isinstance(oldMax, int) or oldMax < wpm[1]):
            stdscr.addstr(7, 0, "New Personal Best!")            
            stdscr.refresh()
        
        self.speedCheckDb.disconnect()
        stdscr.getch()
        
    def calculateWpm(self) -> tuple[int, int]:
        timeTaken = (self.endTime - self.startTime) / 60    # in mins i think
        wordsTyped = len(" ".join(self.userEntry)) / 5
        correctLettersTyped = 0
        for index, word in enumerate(self.userEntry):
            for index1, char in enumerate(word):
                if (index1 < len(self.showing[index]) and char == self.showing[index][index1]):
                    correctLettersTyped += 1 
                    
        correctLettersTyped += len(self.userEntry) - 1      # to account for the spaces
        
        return (round(wordsTyped / timeTaken), round((correctLettersTyped / 5) / timeTaken))
        
    def calculateAccuracy(self) -> int:
        charsRightTotal = 0
        
        for index, word in enumerate(self.userEntry):
            for index1, char in enumerate(word):
                if (index1 < len(self.showing[index]) and char == self.showing[index][index1]):
                    charsRightTotal += 1
                
        return round(charsRightTotal / len("".join(self.userEntry)) * 100)
    


    