""" 
********************************************************
COMP 1005/1405 Section A - Assignment 3

Project Details:
    Name: Eagan Bax
    Date Created: November 4th, 2024

External Libraries Used: random, copy
********************************************************
"""
""" Pseudocode 
        Prompt user input for total rounds of the game
        Initialize the total game score
        for each round:
            Validate the user input for board size and number of ships
            Handle invalid entries 
            Set the board and ships.
            for each shot in the round:
                Request the user to input the assumed ship coordinates
                Display the Hit message (Hit or Miss)
                Display the full board with updated attempts results 
            Show the final state of the board
            Display the user final score of this round
        Display the user final score of the game
"""

import random
import copy

totalScore = 0

def addShip(board, numShips):
    """ Function Description:
            Randomly places the specified number of ships ('S') on the board.
        Parameter(s): 
            board : The list of lists representing the game board
            numShips [int]: The number of ships that user wants on the board
        Return: board which is a list of lists   
    """
    for i in range(numShips):
        while True:
            shipLocation = [random.randint(0,len(board)-1), random.randint(0,len(board)-1)]
            if board[shipLocation[0]][shipLocation[1]] != "S":
                board[shipLocation[0]][shipLocation[1]] = "S"
                break
    return board

def checkSetUpError(size, numShips):
    """ Function Description:
            Validates user input for the size of the board and the number of ships.
        Parameter(s): 
            size [int]: The size of the board
            numShips [int]: The number of ships
        Return [Boolean]: Return True if an error is found or False if there is no error.
    """
    if 2 <= size <= 5 and 1 <= numShips <= (size**2) - 2:
        return False
    else:
        return True

def checkFireError(board, row, col):
    """ Function Description:
            Validates user input for the coordinates to shot a ship
        Parameter(s):
            board : The list of lists representing the game board
            row [int]: The row coordinate entered by the user.
            col [int]: The col coordinate entered by the user. 
        Return [Boolean]: Return True if an error is found or False if there is no error.   
    """
    if board[row][col] == "X" or board[row][col] == "O":
        return True
    else:
        if 0 <= row <= len(board)-1 and 0 <= col <= len(board)-1:
            return False
        else:
            return True

def createBoard(size):
    """ Function Description:
            Creates a size-by-size game board initialized with '~'
        Parameter(s):
            size [int]: The size of the board which will be used to create a board of size x size
                        Example: size 2 will create [ ['~', '~'], ['~', '~']]
        Return: board  
    """
    board = []
    for i in range(size):
        board.append(["~"]*size)
    
    return board

def displayBoard(board, round=True):
    """ Function Description:
            Displays the current state of the board.  If round is True then print out the current
            state of the board without showing the ships 'S'.  Else round is False then print out the
            current state of the board showing hits 'X', misses 'O', ships that have not been hit 'S'
            and everything else '~'.
        Parameter(s):
            board : The list of lists representing the game board.
            round [Boolean] : True if you are print the board after each shot and False to display
            the end of a round version.  Default value of True.
        
        Return: None  
    """
    
    if round == True:
        hiddenBoard = copy.deepcopy(board)
        for i in range(len(hiddenBoard)):
            for j in range(len(hiddenBoard[i])):
                if hiddenBoard[i][j] == "S":
                    hiddenBoard[i][j] = "~"
        for i in hiddenBoard:
            for j in i:
                print(j, end="")
            print()
    elif round == False:
        print("End of round:\n")
        for i in board:
            for j in i:
                print(j, end="")
            print()    
    return

def fireShot(board, row, col):
    """ Function Description:
            Marks a shot on the board.
        Parameter(s):
            board : The list of lists representing the game board
            row [int]: The row coordinate entered by the user.
            col [int]: The col coordinate entered by the user. 
        Return[Boolean]: Return True if a ship was hit and False if the shot missed a ship.     
    """  
    if board[row][col] == "S":
        board[row][col] = "X"
        return True
    else:
        board[row][col] = "O"
        return False

def playRound(board, numShips):
    """ Function Description:
            Main logic for playing one round 
            
            Pseudocode:
            Keep track of number of shots for the round
            Keep track of the score (number of hits) for the round
            Loop until user fires all their shots
                Ask user to enter coordinates for their shot.  Input two numbers separated by a space.
                Validate the shot coordinates using checkFireError function
                Fire a shot using the fireShot function
                Output if the shot is a hit or a miss
                display the board after the shot has been taken displayBoard(board)
            Output "End of round X"
            display the board at the end of the round displayBoard(board, False)
    
        Parameter(s):
            board : The list of lists representing the game board
            numShips [int]: The number of ships
        Return [int]: The number of hits (ships that were hit) for the round.   
    """
    shotsLeft = numShips
    hits = 0
    while shotsLeft > 0:
        while True:
            row, col = map(int, input("Enter the row and column to take a shot (e.g.,2 3): ").split())
            flag = checkFireError(board, row, col)
            if (flag == False):
                break
            else:
                print("Targeted coordinates are invalid, please try again.")
        shotAttempt = fireShot(board, row, col)
        shotsLeft -= 1
        if shotAttempt == True:
            hits +=1
            print(f"\nShot {numShips - shotsLeft} is a Hit!")
        else:
            print(f"Shot {numShips - shotsLeft} is a Miss!")
        displayBoard(board)      
    displayBoard(board, False)

    return hits

def main():    
    """ Function Description:
            Play the game in a designated number of rounds and present the final score to the user.
            You can not change the code in the main function.  If student changes the main function code
            then they will lose 25 marks.
        Parameter(s): No parameters
        Return: None  
    """
    currentRound = 0
    numRounds = int(input("Enter the number of rounds of Battleship you want to play: "))
    flag = True
    while currentRound < numRounds:
        while flag:
            size = int(input("Enter the size of the board: "))
            numShips = int(input("Enter the number of ships: "))
            flag = checkSetUpError(size, numShips)
            if (flag == False):
                break
            else:
                print("You will need to enter the size of the board and number of ships again.")
            
        board = createBoard(size)
        addShip(board, numShips)
        print(f"\nRound {currentRound + 1}:\n")
        hits = playRound(board, numShips)
        global totalScore
        totalScore += hits
        currentRound += 1
    print(f"\nFinal Score after {numRounds} round(s) is {totalScore} out {numShips * numRounds}.")
    return

if __name__ == '__main__':
    main()
