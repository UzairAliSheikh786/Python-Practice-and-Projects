a="ali aKBAR"
b=a.endswith("KBAR")#ye check krta kia waqiay in sy end hota agrr hota to output TRUE otherwise FALSE
print(b)
b=a.startswith("ali")#ye check krta kia waqiay in sy start hota agrr hota to output TRUE otherwise FALSE
print(b)
print(a.capitalize())#1st word ko srf capital krta hai or bakio ko small krdyta hai
b=a.lower()#convert all letters in lowercase
print(b)
b=a.upper()#convert all letters in uppercase
print(b)
b=a.title()#convert every first letter in uppercase and others in lower case
print(b)
b=a.swapcase()#jo letter bara hai usy chota or jo chota hai usy bara krdy
print(b)

# Length and Indexing

b=a.index('a')#jis index pr hoga usy btay ga agr nhi hoga tu error output aay ga
print(b)
b=a.find('j')#jis index pr hoga usy btay ga agr nhi hoga tu -1 output aay ga
print(b)
b=a.replace("aKBAR","AKBAR")
print(b)
#Removing Whitespaces

z=" ali hoo "
b=z.strip() #first or last space khatam krdy gaa
print(b)
b=z.lstrip()#left matlab first strip cancel krta
print(b)
b=z.rstrip()#right matlab last strip cancel krta
print(b)
