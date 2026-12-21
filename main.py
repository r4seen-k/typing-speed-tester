from speedCheck import SpeedCheck
from speedCheckDb import SpeedCheckDb

def main():
    speedCheckDb = SpeedCheckDb()    
    programLoop = True
    
    actions = "\nWPM: check your typing speed \nHistory: view your wpm history \nClear: clear your wpm history"
    actions += "\nDel: delete a specific wpm run \nExit: close the program\n\n"
    
    while (programLoop):
        toDo = input(actions).lower()
        
        if (toDo == "wpm"):  
            words = input("How many words do you want to type (max 200)?")   
            speedCheck = SpeedCheck(int(words))     
            
        elif (toDo == "history"): 
            if (speedCheckDb.readAll() is not None):  
                for run in speedCheckDb.readAll():
                    print(run)
            
        elif (toDo == "clear"):
            speedCheckDb.drop()
            print("cleared histroy")
            
        elif (toDo == "del"):
            id = input("Which id would you like to delete")
            speedCheckDb.delete(int(id))
            print(f"deleted run {int(id)}")
        
        elif(toDo == "exit"):
            programLoop = False
            
        else:
            print("Command unrecognized. Valid commands are \n", actions)
            
    speedCheckDb.disconnect()
    
if (__name__ == "__main__"):
    main()  