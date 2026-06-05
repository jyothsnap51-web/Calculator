def add(P,Q):
    return P+Q
def sub(P,Q):
    return P-Q
def mul(P,Q):
    return P*Q
def div(P,Q):
    return P/Q
print("choose the operation that you want to apply")
print("A-addition")
print("B-subtraction")
print("C-multiplication")
print("D-division")
choice=input("please enter your choice-A/B/C/D : ")
n_1=int(input("enter the first number: "))
n_2=int(input("enter the second number: "))
if choice=='A':
   print(n_1,"+",n_2,"=",add(n_1,n_2))
elif choice=='B':
    print(n_1,"-",n_2,"=",sub(n_1,n_2))
elif choice=='C':
    print(n_1,"*",n_2,"=",mul(n_1,n_2))
elif choice=='D':
    print(n_1,"/",n_2,"=",div(n_1,n_2))
