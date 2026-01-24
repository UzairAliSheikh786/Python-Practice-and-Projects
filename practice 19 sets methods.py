s={1,2,3,4,5,6,6,6,7,7,7,8,8,8,8,8,"Ali","UZAIR"}
t={1,1,2,7,8,9}
print(s)
s.add(34.54)#is ky zariye hum single value set ma add kr skty hai
print(s)
s.update([3, 4, 5])#is ky zariye hum multiple values set ma add kr skty hai
print(s)
s.remove(2)#is ky zariye hum  values set sy delete kr skty hai
print(s)#laikin agr element na ho tu error aayga
s.discard(6)#is ky zariye hum  values set sy delete kr skty hai
#laikin agr element na ho tu error nhi aayga
s.discard(9)  # No error
print(s)
x = s.pop()#randomly kisi bhi value ko delte krdaita ha
print(x)#deleted value ko display krdaita hai
print(s)
s1 = {1, 2, 3}
s1.clear()#sara set empty kar daita hai or output set() aata hai
s1 = s.copy()#s set ki shallow copy s1 ko bnata hai
print(s1)
print(s.union(t))#do sets ka union krta hai
print(s.intersection(t))#do sets ka intersection krta hai
print(s.difference(t))#do sets ka difference krta hai matlab "s" set ka wo elements likhay ga jo "s" or "t" ma same na hoo
print(s.symmetric_difference(t))#do sets ka symetric difference krta hai matlab "s" or "t"set ka wo elements likhay ga jo "s" or "t" ma same na hoo
print(s.issubset(t))#agr "s" set "t" ka subset(t ky andar s ki sari values)hai tu TRUE aayga nhi tu FALSE aayga
print(s.issuperset(t))#agr "s" set "t" ka subset(s ky andar t ki sari values)hai tu TRUE aayga nhi tu FALSE aayga
   #SUBSET is opposite of SUPERSET
print(s.isdisjoint(t))#Dono mein koi bhi common element nahi hai hoga tu true nhi tu false
print(s)
print(len(s))#length display kraiga

print(4 in s)#check krta hai ka ye ala element us ma mojood ha ya nhi
print(max(t))   #maximum element display krata hai
print(min(t))  # minimum display
print(sum(t))  # sum of all elements of set




