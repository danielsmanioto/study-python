def hello() :
  print("Hello from a function")

def somar(numero1, numero2) :
  return numero1 + numero2

def mult(numero1, numero2) :
  return numero1 * numero2

def sub(numero1, numero2) :
  return numero1 - numero2

def div(numero1, numero2) :
  return numero1 / numero2

def kids(*kids):
  youngPosition = len(kids) -1  
  print("The youngest child is " + kids[youngPosition])

def calcular(total, imposto) :
    print("total: " + str(total))
    print("imposto: " + str(imposto))

## Calling

hello()
print(somar(10, 10))
print(mult(10, 10))
print(div(10, 10))
print(sub(10, 10))

kids("daniel", "caroline", "manuela")

calcular(imposto = 120, total = 200)
calcular(200, 150)