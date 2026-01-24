u=("StopAsyncIteration",1,1,2,2,2,2,2,2,2,22,2,34,45.6655,True)
print(u[3])
print(type(u))
z=u.count(2) #in ma variable assign krty hai jb kai list ma zarorat nhi prti
print(z)
#append(), remove(), insert() وغیرہ lists میں ہوتے ہیں، tuples میں نہیں
z=u.index(2) 
print(z)
print(len(u)) #length btata hai tuple
print(10 in u)#check krta value hai tuple ma ya nhi
a=(1,2,3,"uzairalisheikh")
print(u+a) #concatinate krta hai do tuples ko matlaab unhy add krta hai
print(a*3)#tuple a ko 3 dafa repeat krta hai
print(a[1:4]) #tuple slicing krta hai jitna chaho utna display krta ha
az=(10,222,1111,34563,332)
print(max(az))  # maximum btata hai
print(min(az))  # minimum btata hai
print(sum(az))  # sum krta hai sary tuples ko
b=("uza","ali","sheikh","uzair","uzairali")
print(max(b))  # maximum btata hai
print(min(b))  # minimum btata hai
#print(sum(b))  sum krta hai sary tuples ko swaiy strings ky
aa,bb,c,d,e=az #unpacking tuples
print(aa,bb,c,d,e)