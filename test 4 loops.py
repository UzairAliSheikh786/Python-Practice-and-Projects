# #TABLE OF A GIVEN NUMBER


# a=int(input("ENTER A NUMBER:"))
# for i in range(1,11):
#     print(f"{a} x {i} = {a*i}")


# #greet whose name start with s


# l=["uzair","ali","shaukat","sheikh"]
# for i in l:
#     if i.startswith('s'):
#      print("HELLO",i)


# #PRIME NUMBER OR NOT


# n=int(input("ENTER A NUMBER:"))
# for i in range(2,n):
#    if(n%i==0):
#       print("NUMBER IS NOT A PRIME")
# else:
#    print("NUMBER IS PRIME")

# #SUM OF 1ST TEN NATURAL NUMBERS USING WHILE LOOP

# i=1
# sum=0
# while(i<11):
#    sum+=i
#    i+=1
#    print(sum)

#FACTORIAL OF A GIVEN NUMBER using for loop


j=1
n=int(input("ENTER A NUMBER:"))
for i in range(1,n+1):
   j=j*i
print("FACTORIAL IS",j)

#program to print pattern of
#*
#***
#****** for n=3

n = 3
s= 0

for i in range(1, n + 1):
    s += i      # increment stars: 1, 3, 6,...
    print("*" * s)


