
# 5. Repeat program 4 for a list of such words to be censored.

words = ["Donkey", "bad", "ganda"]
# open a file 
with open("file.txt", "r") as f:
    content = f.read()
for word in words:
    content = content.replace(word, "#" * len(word))

with open("file.txt", "w") as f:
    f.write(content)

 # Create a list of words that should be hidden from the file.

# Open the file in read mode.

# Read all the text from the file and store it in the variable 'content'.

# Check each word in the list one by one.

# Find the word in the file and replace it with '#' symbols.
# The number of '#' is the same as the number of letters in the word.

# Open the same file in write mode.

# Save the updated text back into the file.