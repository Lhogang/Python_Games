import random

print("Hi There!! Welcome to the Number Guessing Lhogang Game.")
print("You have 7 chances to choose the numben.\nLet's start the game!!!")

low = int(input("Enter the Lower Number: "))
high = int(input("Enter the higher Number: "))


print("You have 7 chance to guesss the number between 'low' and 'high'. Let's Start!!")

number = random.randint(low, high)
chances = 7
attempts = 0 

while attempts < chances:
    attempts += 1
    
    user_guess = int(input("Enter the Guess Number: "))
    
    if user_guess == number:
        print("your guess is correct!")
        break
   
    elif user_guess > number :
        print("Too high! Try lower one")
        
    elif user_guess < number: 
        print("Too Low!! Try higher")
        
    if attempts == chances:
        print("Sorry the number was: ", number)
    
        