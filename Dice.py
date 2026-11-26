import random

player = random.randint(1,6)

computer = random.randint(1,6)


print("Your dice : " , {player})

print("Computer dice : " , {computer})




if (player > computer ):

    print("Player won the match")

elif (player == computer):

    print("The match is draw!")

else:
    print("Computer is won!")        

