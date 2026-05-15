import random
print("Today we will play Guessing Game")
print("Instructions: ")
print("1:There are 2 types of difficulty level \n(a) EASY- In this level we will toss a coin and you have to guess whether it is Head or Tail \n(b) Hard- We will roll 2 dice and you have to guess the 2 outputs from each dice")
print("2: There will be 3 rounds and on winning each round you will get 5 points ")
print("Choose difficulty level : \n 1. Type 1 for EASY  \n 2.Type 2 for Hard")
level=int(input(" Enter The Difficulty level : " ))
point=0
if level== 1 :
    print ("Type [Head] if your answer is head otherwise [Tail] \nMaintain Punctuation")
    for j in range (3):
        coin_outputs=["Head","Tail"]
        b=random.choice(coin_outputs)
        print ("Rounds left is",3-j )
        for i in range(1):
            a=input("type your answer for tossing a coin : ")
            if a==b:
                print("Awesome, your answer is right and the answer is" ,  b)
                point=point+5
                break
            elif a!=b:
                print("Oh no ! your answer is wrong . The correct is " , b , "better luck next time ^_^ ")     
    print("total point : ",point,"/15")
elif level == 2:

    for j in range (3):
        dice_outputs=[(1, 1),(1, 2),(1, 3) ,(1, 4),(1, 5),(1, 6),(2, 1),(2, 2),(2, 3),(2, 4),(2, 5),(2, 6),(3, 1),(3, 2),(3, 3),(3, 4),(3, 5),(3, 6),(4, 1),(4, 2) ,(4, 3),(4, 4),(4, 5),(4, 6),(5, 1),(5, 2),(5, 3),(5, 4),(5, 5) ,(5, 6),(6, 1),(6, 2),(6, 3),(6, 4),(6, 5),(6, 6)]
        b=random.choice(dice_outputs)
        print ("Rounds left is",3-j )
        for i in range(1):
            a=eval(input("type your answer for two outputs in the dice here : "))
            if a==b:
                print("Awesome, your answer is right and the answer is" ,  b)
                point=point+5
                break
            elif a!=b:
                print("Oh no ! your answer is wrong . The correct is " , b , "better luck next time ^_^ ")     
    print("total point : ",point,"/15")


     
