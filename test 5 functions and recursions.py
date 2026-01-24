def sum(a,b,c):
    return a+b+c
d=int(input("Enter Number 1:"))
e=int(input("Enter Number 2:"))
f=int(input("Enter Number 3:"))
g=sum(d,e,f)
print(f" SUM of {d},{e},{f} IS:{g}")





def great(a,b,c):
    if(a>b and a>c):
        print(f"{a} is the greater")
    if(b>c and b>c):
        print(f"{b} is the greater")
    if(c>b and c>a):
        print(f"{c} is the greater")
d=int(input("Enter Number 1:"))
e=int(input("Enter Number 2:"))
f=int(input("Enter Number 3:"))
g=great(d,e,f)




def tempconvert(c):
    return c*1.8+32
f=int(input("Enter Temperature in celsius:"))
t=tempconvert(f)
print(f"Your Farenhiet Temperature is {t}")

print("HELLO GUYZ",end="")
print(",MY NAME IS UZAIR ALI")





def recurs(a):
    if(a>1):
      return a+ recurs(a-1)
    else:
       return 1         
n=(int(input("Enter a Natural Number:")))
if(n>0):
 t=recurs(n)
 print(f"THE Sum of Natural Numbers till {n} is {t}")




def asterik(n):
    for i in range(n,0,-1):
       print("*"*i)
       i-=1
       #OR
       '''
       while(n>0):
        print("*"*n)
        n-=1
       '''
a=int(input("Enter A number to print stars:"))
asterik(a)



def inchtocenti(a):
    return a*2.54
b=int(input("Enter INCHES:"))
c=inchtocenti(b)
print(f"{b} inches means {c} centimetres")




def list1():
    l=[]
    n=int(input("HOW MANY WORDS YOU WANT TO ENTER IN LIST:"))
    for i in range(1,n+1):
     w=input("Enter A word in List")
     l.append(w.strip())
    m=int(input("Do you want to remove any word(1/0):"))
    if(m==1):
       o=input("Enter word:")
       if o in l:
        l.remove(o)
       else:
         print(f"{o} is not presented in list of {l}")

       print(l)
list1()




def table(a, b):
    if b == 0:
        return
    table(a, b - 1)  
    print(f"{a} x {b} = {a * b}")  

c = int(input("Enter a digit FOR ITS TABLE: "))
d = int(input("Kaha tk table chalani hai: "))
table(c, d)
