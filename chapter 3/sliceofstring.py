a="peter parker "
a[0:3]#slice is not method so we dont write a.slice 
print(a[0:3]) # in a string index is start from a 0 
# here 0 is p ,1 is e , 2 is r nor include 3(end)
# if negtive index is given
a[-4:-1]  
a[8:11]# check digaram in a noees and take a coorsponding index in postlive 
print(a[-4:-1])
print(a[:4]) # is same as print(name[0:4])
print(a[1:]) # is same as print(name[1:5])
word = "amazing"
word[1:6:2] # mzn

# Index positions:
# a m a z i n g
# 0 1 2 3 4 5 6

# Start at index 1 → 'm'
# Jump 2 steps → index 3 → 'z'
# Jump 2 steps → index 5 → 'n'
# Stop because the next jump reaches/passes index 6