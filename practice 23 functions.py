def sum():
    a=int(input("ENTER NUMBER 1:"))
    b=int(input("ENTER NUMBER 2:"))
    c=int(input("ENTER NUMBER 3:"))
    sum=(a+b+c)
    print("SUM OF 3 NUMBERS ARE:",sum)
sum()
print("GOOD PYTHON")
sum()
print("GOOD PYTHON")
sum()
print("GOOD PYTHON")
sum()
print("GOOD Cpp")




#function with arguments
def gret(name, ending):
    print("GOOD DAY " + name)
    print(ending)

def religi():
    a = input("ENTER YOUR NAME: ")
    c = input("ENTER YOUR RELIGION (in small case): ")

    # Default message
    b = "Goodbye"

    if c == "muslim":
        b = "Allah Hafiz"
    elif c == "sikh":
        b = "Sat Sri Akal"
    elif c == "christian":
        b = "Goodbye, God Bless You"
    elif c == "hindu":
        b = "Namaste"

    gret(a, b)

# Loop to enter more
while True:
    religi()
    d = input("DO YOU WANT TO ENTER MORE? (Y/N): ")
    if d.lower() != "y":
        break

#function with default arguments

def gret(name, ending="THANK YOU BRO"):
    print("GOOD DAY " + name)
    print(ending)
gret("UZAIR")
gret("KATRINA","THANK YOU SIS")