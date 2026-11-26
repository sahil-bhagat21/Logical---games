import random

computer = random.choice([0 ,-1 , 1 ])
a = int(input("Enter your choice : "))
aDict = { "S" : 0 , "G" : 1 , "W" : -1  }
reverseDict = { 1 : "Gun" , 0 : "Snake" , -1 : "Water"}

you = a

print(f"You chose {reverseDict[you]}\n computer chose {reverseDict[computer]}")

if(computer == you ):
    print("The match was draw,,")

else:
    if(computer==-1 and you == 0):
        print("Computer is won!")


    elif(computer==0 and you == -1):
        print("computer won!")


    elif(computer==1 and you == -1):
        print("You won!")


    elif(computer==-1 and you == 1):
        print("computer won!")


    elif(computer==1 and you == 0):
        print("computer won!")


    elif(computer==0 and you == 1):
        print("You won!")

    else:
        print("Something went wrong!")    

      






