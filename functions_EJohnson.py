"""
/************************************************************/
/* Author: Enzo Johnson                                     */
/* Major: Information Technology                            */
/* Creation Date: April 16, 2026                            */
/* Due Date: April 17, 2026                                 */
/* Course: CPSC123 020                                      */
/* Professor Name: Prof. Walther                            */
/* Assignment: functions                                    */
/* Filename: functions_EJohnson.py                          */
/* Purpose: This program will execute a game of 'Pig'       */
/* between a user and a computer. The game will run until   */
/* Either the user or the computer reaches 40 points.       */
/************************************************************/
"""
import random as rand # random imported for randint
def welcome_message(): # welcome_message() displays a welcome message as well as instructions on how the game is played.
    message = "Welcome to 'Pig', a dice game!"
    print("%25s" % " ") # indentation for neatness
    print("%32s" % message)
    print("-" * 50) # hyphens added to create a neat output
    print("""Instructions:
In this game, a user and a computer opponent roll a 6-sided
die each round. If the value of the die is a 1, the player
that rolled the 1 loses all of their points.

Otherwise, the player gets the value of the die added to
their point. The first player to reach 40 points wins!
If both the user and the computer reach 40 points,
whoever is closer to 40 wins! If both players reach the same
score above 40, it is a tie!
""")
    print("-" * 50)
    
def gameplay_func(): # gameplay_func() is the core function that runs the game.
    username = input("What is your name: ") 
    user = 0 # initializes a counter for both the user and computer score
    computer = 0
    userTurn = 0 # initializes a counter for the previous turn that each player took
    computerTurn = 0 # enables the final conditional statements to callback to the previous turn if a tie is reached
    while user < 40 and computer < 40: # core while loop
        input(f"Press 'Enter' to roll the die {username}!") # takes user input to prevent the loop from executing all at once
        userTurn = rand.randint(1, 6) # records the turns taken
        computerTurn = rand.randint(1,6)
        userPointsEarned = check_dice(userTurn) # calls to the check_dice function in case a 1 is rolled and score needs to be reverted to 0
        computerPointsEarned = check_dice(computerTurn)
        if userPointsEarned == 0: # conditional statements for both user and computer that sets score to 0 if necessary or adds roll to total score
            user = 0 
        else:
            user += userPointsEarned
        if computerPointsEarned == 0:
            computer = 0
        else:
            computer += computerPointsEarned 
        print(f"{username} rolled a {userTurn}") # displays what each player rolled
        print(f"Computer rolled a {computerTurn}")
        display_scoreboard(user, computer) # calls to the display_scoreboard() function to show current score
    if user > 40: # conditional statements that logically determine the distance between each score and 40. If the score is closer to 40 it will declare a winner
        userDist = user - 40
    else:
        userDist = 40 - user

    if computer > 40:
        compDist = computer - 40
    else:
        compDist = 40 - computer

    if userDist < compDist:
        print(f"{username} wins!")
    elif compDist < userDist:
        print("Computer wins!")
    elif userTurn > computerTurn:
        print(f"{username} wins!")
    elif computerTurn > userTurn: 
        print("Computer wins!")
    else:
        print("TIE!")
        

def check_dice(x): # the check_dice() function calls back to the gameplay_func() and determines if a player rolled a one in which case it returns a zero
    if x == 1:
        return 0
    else:
        return x

def display_scoreboard(x, y): # the display_scoreboard() function simply prints the current score after each turn
    print("\n" + "-" * 50) # new line breaks and hyphens added for organizational purposes
    print("Score")
    print("\n")
    print(f"User Score: {x}")
    print(f"Computer Score: {y}")
    print("-" * 50 + "\n")
    


def main(): # the main function
    welcome_message()
    gameplay_func()

if __name__ == "__main__":
    main()

