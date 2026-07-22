a="peter"
b="parker"
# 1. len() returns the length of the string.
print(len(a))
# endswith() checks if a string ends with given text.
print(a.endswith("ter"))
# . count() counts total occurrences of a character.
print(a.count("e"))
# . capitalize() capitalizes the first character.
print(a.capitalize())
# lowercase
print(a.lower())
# uppercase
print(a.upper())
# 5. find() returns the index of first occurrence
print(a.find("e"))
#  replace(old word, new word) replaces the old word with the new word in the string
print(a.replace("e", "a"))