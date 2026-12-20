from speedCheck import SpeedCheck

def main():
    words = input("How many words do you want to type (max 200)?")
    speedCheck = SpeedCheck(int(words))
    
if (__name__ == "__main__"):
    main()  