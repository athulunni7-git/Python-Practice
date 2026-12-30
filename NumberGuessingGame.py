import random

random_num = random.randrange(1,25)

num = int(input("Enter A Random Number Between 1 - 25 "))

count = 1

while num != random_num:
    count += 1
    
    if num > random_num:
        num = int(input("Big Number Try Again "))
    else:
        num = int(input("Small Number Try Again "))
        
        
print("Congrats You Guessed It Right 🔥",num)
print("Number of Attempt" , count)
        