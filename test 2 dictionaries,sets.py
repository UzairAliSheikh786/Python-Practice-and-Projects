# 1. Write a program to create a dictionary of URDU words with values as their English
# translation. Provide user with an option to look it up!
word={
    "madad": "Help",
    "kursi":"chair",
    "kanghi":"comb" 
}
w=input("ENTER urdu word for english meaning:" )
print(word[w])


# 2. Write a program to input eight numbers from the user and display all the unique numbers (once).
s=set()
n=int(input("ENTER A NUMBER:"))
s.add(int(n))
n=int(input("ENTER A NUMBER:"))
s.add(int(n))
n=int(input("ENTER A NUMBER:"))
s.add(int(n))
n=int(input("ENTER A NUMBER:"))
s.add(int(n))
n=int(input("ENTER A NUMBER:"))
s.add(int(n))
n=int(input("ENTER A NUMBER:"))
s.add(int(n))
n=int(input("ENTER A NUMBER:"))
s.add(int(n))
n=int(input("ENTER A NUMBER:"))
s.add(int(n))
print(s)
#WHAT WILL BE THE LENGTH OF
s=set()
s.add(20)
s.add(20.0)
s.add('20')
print(len(s))

# 6. Create an empty dictionar Allow 4 friends to enter their favorite language as value and use key as their names. Assume that the names are unique.
d={}
name=(input("ENTER NAME:"))
lang=(input("ENTER LANGUAGE:"))
d.update({name:lang})

name=(input("ENTER NAME:"))
lang=(input("ENTER LANGUAGE:"))
d.update({name:lang})

name=(input("ENTER NAME:"))
lang=(input("ENTER LANGUAGE:"))
d.update({name:lang})

name=(input("ENTER NAME:"))
lang=(input("ENTER LANGUAGE:"))
d.update({name:lang})
print(d)