# len(s): Returns 4, the length of the set
# s.remove(8): Updates the set s and removes 8 from s.
# s.pop(): Removes an arbitrary element from the set and return the element removed.
# s.clear(): empties the set s.
# s.union({8,11}): Returns a new set with all items from both sets.
# s.intersection({8,11}): Returns a set which contains only item in both sets {8}.

s1 = {1,2,3,4,5}
s2 = {8,9,10,45,67}

print(len(s1))          # 5
s1.remove(3)
print(s1)               # {1,2,4,5}
print(s1.pop())         # Removes and prints a random element
s1.clear()
print(s1)               # set()
print(s1.union(s2))     # {8,9,10,45,67}
print(s1.intersection(s2)) # set()
 # make sure dont do print(s1.remove(3))