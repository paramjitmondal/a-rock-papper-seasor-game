#So basically its a rock papper seasor game using python language lets start:
import random
print("👋😊 Hello! Lets start👋😊 >>>>>>>>>")
choice=["rock","paper","scissors"]
user=(input("Enter your choice (rock, paper, or scissors): ")).lower()
computer=random.choice(choice)

if user == computer:
    print("🟰🟰TIEEEEEE🟰🟰")


elif user =="rock" and computer=="scissors":
    print("YOU WINNN🥳🥳🥳")
elif user =="paper" and computer=="rock":
    print("YOU WINNN🥳🥳🥳")
elif user =="scissors" and computer=="paper":
    print("YOU WINNN🥳🥳🥳")

elif user =="paper" and computer=="scissors":
    print("YOU Lost😞😞😞 computer win")
elif user =="scissors" and computer=="rock":
    print("YOU Lost😞😞😞 computer win")
elif user =="rock" and computer=="paper":
    print("YOU Lost😞😞😞 computer win")
    
else:
    print("❌❌❌❌❌❌PLEASE INPUT VALID TEXT❌❌❌❌❌❌ ")



    
    