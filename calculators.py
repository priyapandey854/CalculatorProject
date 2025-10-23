def add(a, b):
    return a+b

def subtract(a, b):
    return a-b

def multiply(a, b):
    return a*b

def divide(a, b):
    if(b==0):
        return "cannot divided by zero"
    return(a/b)

print("welcome calculaters :")
a=float(input("enter the number a:"))
b= float(input("enter the number B :"))
op= input("select operators +,-,,/")
if op=='+':
    print('result :',add(a, b))
elif op=='-':
    print('result :',subtract(a, b))
elif op=='*':
    print('result :',multiply(a, b))
elif op=='/':
    print('result :',divide(a, b))

else:
    print("not fiend")