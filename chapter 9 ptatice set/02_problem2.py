
# Import the random module to generate a random score.
import random

# Create a function named 'game'.
def game():

    # Print a message that the game has started.
    print("You are playing the game..")

    # Generate a random score between 1 and 62.
    score = random.randint(1, 62)

    # Open the file that stores the highest score.
    with open("hiscore.txt") as f:

        # Read the highest score from the file.
        hiscore = f.read()

        # Check if the file is not empty.
        if(hiscore != ""):

            # Convert the file data (text) into an integer.
            # beacuse in txt file all content in string foment so convert into a integer
            hiscore = int(hiscore)

        # If the file is empty, set the highest score to 0.
        else:
            hiscore = 0

    # Display the player's current score.
    print(f"Your score: {score}")

    # Check if the current score is greater than the highest score.
    if(score > hiscore):

        # Open the file in write mode to save the new highest score.
        with open("hiscore.txt", "w") as f:

            # Convert the score to a string and write it into the file.
            f.write(str(score))

    # Return the current score from the function.
    return score

# Call the function to start the game.
game()