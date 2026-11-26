import random

computer = random.choice ([1, 2 ,3 ])
a = int(input("Enter your choice:"))
dict = {"R" : 1 , "P" : 2  , "S" : 3}
reversedict = {1 : "Rock" , 2 : "Scissors" , 3 : "Paper" }

you = a

print(f"Your choose :{reversedict[you]} \n Computer choose : {reversedict[computer]}"  )

if(computer == a):
    print("nobody wins the match!")

else:

    if(computer == 1 and a == 2):
        print("Computer win!")

    elif(computer == 2 and a == 1):
        print(" You win!")


    elif(computer == 1 and a == 3):
        print(" You win!")


    elif(computer == 3 and a == 1):
        print(" Computer win!")


    elif(computer == 2 and a == 3):
        print(" You win!")


    elif(computer == 3 and a == 2):
        print(" You win!")

             
        
             
