This program was created for an assignment in a scientific programming class and will simulate a game of "Pig" where two dice will be rolled each turn until either the user or the computer reaches 40 points. 

Psuedo-code:
1.	Program is run
2.	Random is imported
3.	Welcome message, gameplay, check dice, and scoreboard display functions are defined
4.	Main is defined
5.	Call to main function begins
6.	Welcome message function is called which displays the instructions and welcome message
7.	Gameplay function is called and requests username
8.	User and computer score is set to 0
9.	User and computer roll is set to 0
10.	The while loop executes
11.	User is prompted to enter to roll
12.	User and computer rolls are randomly generated
13.	Check dice is called to determine whether a 1 is rolled or not to see if score needs to be reset to 0, if not adds to total score
14.	Display scoreboard function is called which displays both user and computer score
15.	The while loop ends when either user or computer reaches 40 points
16.	If user reaches above 40 points first, user winner declaration is printed to terminal
17.	If computer reaches above 40 points first, computer winner declaration is printed to terminal
18.	If both computer and user reach above 40 points, the player closer to 40’s winner declaration is printed to terminal
19.	If both computer and user reach the same score above 40 points, a tie is printed in the terminal
20.	Program terminates

Constraints:
-	The user must know that the program will not continue unless interacted with (hitting the enter key to roll the die)
-	The game will end after both players turns are taken so that there is a possibility for a tie to occur or the tie breaker if the scores are different but above 40
-	The terminal window needs to be at a large enough size so that the formatting looks correct

Assumptions:
- The die is cast randomly using the randint and is stored as an integer
- The game progresses in rounds where each player has their own roll
- The game cannot go backwards, once a roll occurs it cannot be undone
- When prompted to hit enter, it does not matter if anything is typed in the terminal. The program will proceed regardless of what is written if enter is pressed.
