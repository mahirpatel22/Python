# 5. Label the program written in problem 4 with comments.
import os

# Specify the directory path
path = "."

# Print the contents of the directory
for item in os.listdir(path):
    print(item)