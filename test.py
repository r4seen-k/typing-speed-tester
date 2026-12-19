
from wonderwords import RandomWord


text = ""
while (len(text) < 65):
    text += RandomWord().word()
    text += " "
    
print(text)