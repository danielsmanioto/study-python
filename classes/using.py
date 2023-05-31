import json 

from pessoa import Person

#Criando objeto pessoa e imprimindo na tela
person = Person("John", 36)
print(person.name)
print(person.age)

# convert to json
jsonStr = json.dumps(person.__dict__)
print(jsonStr)
