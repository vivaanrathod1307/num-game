import random
playing=True
num=str(random.randint(10,20))
while playing :

 guess=input("enter your number")
 if guess==num:
  print("you won the game")
  break
else:
   print("try again")

print(num)
