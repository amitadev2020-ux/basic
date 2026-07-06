#rule base AI chat bot project

import datetime
import time

name=input(" swagat h ,Please enter your name: ")
presenthour = datetime.datetime.now().hour


if 5 <= presenthour <= 11:
    print("Good Morning! ",name)
    if 11 <= presenthour <= 17:
        print("Good afternoon",name)
    elif 17 <= presenthour <= 20:
            print("Good evening",name)
    else:
          print("Good night",name)

print("Namaste! Welcome to your chatbot project. ")
print("you can ask me basic questions type 'bye' to from the bot")
# chat bot memory creation.
responce = {
    "Hello":"Welcome to the chatbot. How can I help you?",
    "How are you?":"I am fine, thank you! ",
    "What is your name?":"My name is Chatbot.",
    "Who are you?":"I am a smart AI chat bot.",
    "motivate me":"keep going, and every  bug your project make you a better developer.",
    "happy":" great to hear that, keep smiling and coding.",
    "bye":"Goodbye! Have a great day!"

}
#methode function to get responce of bot

def getresponceofbot(userinput):
     userquestion = userinput.lower()
     for key in responce:
       if key in userquestion:
            return responce[key]

       "Sorry, Am not able to tell that, i am still learning mode."


#take youse input and give response
while True:
    userinput = "plz ask me your question"
    reply =getresponceofbot(userinput)
    print("bot responce is :",reply)
    if "bye" in userinput.lower():

      break
