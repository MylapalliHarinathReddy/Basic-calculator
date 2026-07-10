def add(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2
def mult(n1,n2):
    return n1*n2
def div(n1,n2):
    return n1/n2
operations={
    "+":add,
    "-":sub,
    "*":mult,
    "/":div
}
def calculator():
    something=True
    for item in operations:
        print(item)
    num1=float(input("Enter the  number:\n"))
    while something:
        symbol=input("Enter the operation you want to perform:\n")
        num2=float(input("Enter the other number:\n"))
        res=operations[symbol](num1,num2)
        print(f"{num1} {symbol} {num2}={res}")
        choice=input("do you want to continue with result type yes or no\n").lower()
        if choice=="yes":
            num1=res
        else:
            something=False
            print("\n"* 30)
            calculator()
calculator()
    

    