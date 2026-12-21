from speedCheck import SpeedCheck
from speedCheckDb import SpeedCheckDb

def main():
    speedCheckDb = SpeedCheckDb()    
    programLoop = True
    
    actions = "\nWPM: check your typing speed \nHistory: view your wpm history \nClear: clear your wpm history"
    actions += "\nDel: delete a specific wpm run \nStats: view your stats \nExit: close the program\n\n"
    
    while (programLoop):
        toDo = input(actions).lower().strip()
        
        if (toDo == "wpm"):   
            mode = input("Select difficulty (Easy, Medium, or Hard)\n").lower().strip()
            words = input("How many words do you want to type (max 40)? \n")  
            speedCheck = SpeedCheck(int(words), mode)     
            
        elif (toDo == "history"): 
            vals = speedCheckDb.readAll()
            if (vals is not None):
                for run in vals:
                    elements = ["ID: ", ", Words: ", ", Raw WPM: ", ", Net WPM: ", ", Accuracy: ", ", Mode: "]
                    toStringRun = ""
                    
                    for index, value in enumerate(run):
                        toStringRun += elements[index]
                        toStringRun += str(value)
                                            
                    print(toStringRun)
            
        elif (toDo == "clear"):
            speedCheckDb.drop()
            print("cleared histroy")
            
        elif (toDo == "del"):
            id = input("Which id would you like to delete")
            speedCheckDb.delete(int(id))
            print(f"deleted run {int(id)}")
            
        elif (toDo == "stats"):
            statsType = input("Total, easy, medium, or hard stats? ").lower().strip()
                                    
            stats = speedCheckDb.calculateConditionalStats(statsType) if statsType != "total" else speedCheckDb.calculateStats()
            netMAD = speedCheckDb.calculateMAD("NetWPM") if statsType == "total" else speedCheckDb.calculateConditionalMAD("NetWPM", statsType)
            print(f"Highes Net WPM: {stats[0]}, Average WPM: {stats[1]}, MAD: {netMAD}, Average Accuracy: {stats[2]}, Number of Trials: {stats[3]}, Mode: {statsType}")
        
        elif(toDo == "exit"):
            programLoop = False
            
        else:
            print("Command unrecognized. Valid commands are: \n")
            
    speedCheckDb.disconnect()
    
if (__name__ == "__main__"):
    main()  