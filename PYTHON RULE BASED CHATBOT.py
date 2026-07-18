# AI RULE BASED CHAT-BOT 
import datetime
import pandas
import time

name =input(("Enter Your Name :-  "))
presentHour=datetime.datetime.now().hour

if 5<=presentHour<=12:
    print("Good Morning USER : ",name)
elif 12<presentHour<=17:
    print("Good Afternoon USER : ",name)
elif 17<presentHour<=20:
    print("Good Evening USER : ",name)
else :
    print ("HELLO!,",name)    

print ("NAMASTE! WELCOME TO THE CHAT_BOT ")
print ("YOU CAN ASK ME BASIC QUESTIONS , TYPE 'BYE' TO EXIT :-  ")

# CHAT_BOT MEMORY CREATION 

responses = {
    "hello": "Hi, Welcome. How Can I Help You?",
    "how are you": "I Am Fine Thankyou",
    "who are you": "I am A Smart AI CHAT_BOT",
    "how is your mode?": "ALWAYS GOOD",
    "bye":"BYE SEE YOU",
}

#METHOD/FUNCTION TO GET RESPONSE OF CHAT_BOT

def getResponseofBot (userQuestion):
    userQuestion=userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses [eachKey]
    return "SORRY , I AM UNABLE TO GET YOUR QUESTION, I AM STILL IN LEARNING MODE "


#TAKE USER INPUT 

while True:
    UserInput=input("Please Ask Your Question :-  ")
    reply=getResponseofBot(UserInput)
    print("BOT RESPONSE, ",reply)


    if 'bye' in UserInput.lower():
        break
