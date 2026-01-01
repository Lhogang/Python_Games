# importing random integer value from the python already made code
import random

# printing the information for the user about the rules
print("Rock, Scissor and Paper game!!","\nlets!! begin")
print()
print ("Rock vs Paper = paper wins ", "\nRock Vs Scissor = Rock ", "\nPaper Vs Scissor = Scissor")
print()

# initializing loop for whole program
while True:
    print("Enter the Number as : 1(Rock), 2(Paper), 3Scissor)")
    
    # user input
    num = int(input("Enter the number: "))
    print()
 
    
    # nesting loop inside the loop
    while num < 1 or num > 3:
        print("Please choose the right number from 1 - 3 ")
        
        
        
    # if elif condition
    if num == 1:
        num_name = 'Rock'
    
    elif num ==2:
        num_name = 'Paper'
    elif num == 3:
        num_name = 'Scissor'
        
    # printing the user input
    print ("user input is :", num_name)
    print ("Now it computer time")
    print()
    
    # Computer choosing the value from 1 to 3
    com_num = random.randint(1,3)
    
    # if elif conditon for computer turn
    if com_num == 1:
        com_num_name = 'Rock'
        
    elif com_num == 2:
        com_num_name = 'Paper'
    
    elif com_num ==3:
        com_num_name ='Scissor'
     
    # printing the computer turn value 
    print("Computer choics is:", com_num_name)
    print(num_name, "VS", com_num_name)
    print()
    
    # main logic user vs computer
    if num == com_num:
        print("Its a Tie")
             
    elif (num == 1 and com_num ==2) or (num == 2 and com_num ==1):
        print("User Wins!!", num_name)
    else:
        print("Computer Wins", com_num_name)
    
    # Playing again
    ans = input("Do you want to play again:(y/n): " ).lower()
    if ans == 'n':
        break
    
print("Thanks for playing")
        
    
    
    
    
    






