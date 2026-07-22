# a.items(): Returns a list of (key,value) tuples.
# a.keys(): Returns a list containing dictionary's keys.
# a.update({"friends":}): Updates the dictionary with supplied key-value pairs.
# a.get("name"): Returns the value of the specified keys


a={
    "name": "peter",
    "country":"usa",
    "age ":25,
    "marks_in_last_3exam":[67,78,89] # we can also add a tuple and list in a dictionary
}

print(a.items())
print(a.keys())
print(a.update({"age ":26}))
print(a.get("country"))
#print(a.get("friends")) it is give a none 
# print(a["friends"]) it is give a error this is huge difference 