
def hello() : 
   print("Ola meu nome é daniel") 
   print("Ola meu nome é daniel") 
   print("Ola meu nome é daniel") 
   print("Ola meu nome é daniel") 
 
def executeforever() : 
   i = 0
   execute = True
   while execute :
       i = i + 1 
       print(i)
       if i >=10 :
            execute = False

def compare(idade, nome, sexo) :
    if idade > 18 and nome == "Daniel" and sexo == "M" : 
        print("Permitido")
    elif idade > 18 and (nome != "Daniel" or  sexo != "M") :
        print("Quase permitodo")
    else :
       print("Não permitido")    

#hello()
#executeforever()
compare(35, "Daniel", "M")

nulo = None
nulo = 'Daniel Augusto Smanioto'
if (nulo is None) != True :
    print(nulo)

# .....
name = 'John'
message = f'Hi {name}'
print(message)
# .....
