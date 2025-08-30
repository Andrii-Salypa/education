def isIsogram (string):
    return len(string) == len(set(string.lower()))

print(isIsogram('Dermatoglyphics'))