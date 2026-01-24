#1. Write a program to find the greatest of four numbers entered by the user.
a=int(input("ENTER NUMBER 1:"))
b=int(input("ENTER NUMBER 2:"))
c=int(input("ENTER NUMBER 3:"))
d=int(input("ENTER NUMBER 4:"))
big=a
if(b>big):
    big=b
if(c>big):
    big=c
if(d>big):
    big=d

print("THE GREATER NUMBER IS:",big)
# Q2: Pass or Fail (3 subjects, total >= 40% and each >= 33%)
a=int(input("ENTER NUMBERs of SUBJECT 1:"))
b=int(input("ENTER NUMBERs OF SUBJECT  2:"))
c=int(input("ENTER NUMBERs OF SUBJECT  3:"))
t=(a+b+c)/3
if(t>=40 and a>=33 and b>=33 and c>=33):
    print("PASSEDDDDDDDDDDD")
else:
    print("BETTER LUCK NEXT TIME")

#SPAM COMMENT DETCTION
comment = input("Enter your comment: ").lower()

if ("make a lot of money" in comment or 
    "buy now" in comment or 
    "subscribe this" in comment or 
    "click this" in comment):
    print("Spam Comment")
else:
    print("Not a Spam Comment")

# Q4: Username < 10 characters
a=input("ENTER USERNAME:")
if(10>len(a)):
    print("it contains less than ten characters")
else:
    print("it contains more than or equal ten characters")

# Q5: Name present in list or not
u=["uzair","ali","moeed"]
a=input("ENTER YOUR NAME:")
if(a in u):
    print("NAME IS PRESENT IN LIST")
else:
    print("NAME IS NOT PRESENT IN LIST")

# Q7: Check if "Uzair" is in post
post=input("ENTER POST:")
if("Uzair".lower() in post.lower()):#lower() is liay lgaya dono ky sath agr written time uzair ky kuch lafz bary choty hojaiy tu masla na bnaiy 
    print("POST IS TALKING ABOUT UZAIR")#checking time uzair bhi lower ma convert hoga or post jo likhi wo sari bhi agr uzair howa tu print ho jai ga uzair
else:
    print("POST IS NOT TALKING ABOUT UZAIR")
