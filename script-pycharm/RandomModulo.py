import random

print(random.randrange(0, 50))
print(random.randrange(0, 50, 10))

###########################

def getPassword() :
    password = random.randrange(0, 100, 1)
    print(password)

getPassword()