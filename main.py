import random
print("Welcome to the 'Guess the Number' game ")
print("Go ahead, try anything... this code is unbreakable ")
print("-"*50)
play = True
while play == True:
    TheCondition = False
    totalTry = 0
    randomValue = random.randint(1, 100)

    while TheCondition == False:
        ask1 = True
        ask2 = True

        totalTry += 1
        num1 = input("guess the number between 1-100 :  ")

        if not num1.isdigit():
            print("this input is not allowed.")
            continue
        else:
            num1=int(num1)
        if num1 <= 0 or num1 > 100 :
            print("invalid value,Please enter a number from 1 to 100 only.")
        elif num1 == randomValue:
            print("Congratulations !!")
            print("total Try="+str(totalTry))
            while  ask1 == True :
                playAgain = input("Do you want to play again? 1-Yes 2-NO")

                if not playAgain.isdigit():
                    print("invalid choice please press 1 for play again or 2 for logout")
                    continue
                else:
                    playAgain = int(playAgain)

                if playAgain != 1 and playAgain != 2:
                     print("invalid choice please press 1 for play again or 2 for logout")
                     continue

                elif playAgain == 1:
                        play = True
                        ask1 = False
                elif playAgain == 2:
                        play = False
                        ask1 = False
            TheCondition = True
        elif num1 > randomValue:
            print("your num is higher than the Correct value!!")
            print("try again")
        elif num1 < randomValue:
            print("your num is lower than the Correct value!!")
            print("try again")
