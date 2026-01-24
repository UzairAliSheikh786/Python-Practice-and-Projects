import os
if os.path.exists("myfiler.txt"):#CHECK THAT FILE EXIST OR NOT
    print("FILE MOJOOD HAI")
else:
    print("NA G FILE NAHI HAI IDHAR")

if os.path.exists("myfiler.txt"):
    os.remove("myfiler.txt") #file delete krta hai
else:
    print("NO FILE EXISTS LIKE THAT")
'''
os.rename("new file.txt","new filer.txt")    #Rename a file
'''
with open("new filer.txt","r") as file:
    lines=file.readlines()             #FILE KI IK IK LINE KO PRINT KRATA HAI
    print("line no 1 is:",lines[0])
    print("line no 2 is:",lines[1])
   
   
        