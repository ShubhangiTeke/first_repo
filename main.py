import arith
import arith1

num1 = int(input("Enter your number : "))
num2 = int(input("enter second number : "))
 
res = arith.add(num1,num2)
print("Addition : ",res) 

res = arith.substract(num1,num2)
print("Substract : ",res)

res = arith1.multiply(num1,num2)
print("Multiply : ",res)

res = arith1.divide(num1,num2)
print("division : ",res)