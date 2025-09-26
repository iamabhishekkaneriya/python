# sum of two number using user input
print("sum of two number using user input")
a = int(input("enter the value of a: "))
b = int(input("enter value of b: "))

print("Sum of two number using user input: ",a+b)

print("sum of two number using function ")

def add(a,b):
    return a+b

a = int(input("enter the value of a: "))
b = int(input("enter value of b: "))
print("Sum of two number using function: ",add(a,b))



#class define sum of two number
print("class define sum of two numbers")
class calculate:
    def sum(a,b):
        return a+b

a = int(input("enter the value of a: "))
b = int(input("enter value of b: "))
print("Sum of two number using function: ",calculate.sum(a,b))




