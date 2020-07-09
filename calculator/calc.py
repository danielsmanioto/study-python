# Functions
def somar(number1, number2) :
    return number1 + number2

def multiplicar(number1, number2) :
    return number1 * number2

def subtrair(number1, number2) :
    return number1 - number2

def dividir(number1, number2) :
    return number1 / number2

# Executing

NUMEBER1 = 10
NUMEBER2 = 10

soma = somar(NUMEBER1, NUMEBER2)
print("soma " + str(soma))

mult = multiplicar(NUMEBER1, NUMEBER2)
print("mult " + str(mult))

sub = subtrair(NUMEBER1, NUMEBER2)
print("sub " + str(sub))

div = dividir(NUMEBER1, NUMEBER2)
print("div " + str(div))

# Testing
isTrue = soma == 20 and mult == 100 and sub == 0 and div == 1
if isTrue:
    print("Tested as success")
else :
    print("Teste failt Expected True but returned " + str(isTrue) )



