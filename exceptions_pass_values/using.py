import exception
import sys

#Exibindo valores (debug) 
print(sys.argv)
print(sys.argv[1])
print(sys.argv[2])

exception.calculate(int(sys.argv[1]), int(sys.argv[2]))

