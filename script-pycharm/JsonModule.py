import json

employyee_data = '''
{
    "name": "Daniel",
    "age": 33,
    "married": true
}
'''

print(employyee_data)

data = json.loads(employyee_data)

print(data["name"])
print(data["age"])
print(data["married"])



