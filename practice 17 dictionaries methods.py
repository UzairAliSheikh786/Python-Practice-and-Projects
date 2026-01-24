student = {
 "name":"uzair",
 "semester": 3,
 "CGPA":3.90,
 "marks":[60,59.67,67,50],
 "grade":"A",
 "city":"RAWALPINDII",
 0:"GEO"
}
student2 = {
 "name":"uzair",
 "semester": 3,
 "CGPA":3.90,
 "marks":[60,59.67,67,50],
 "grade":"A",
 "city":"RAWALPINDII",
 0:"GEO"
}
print(student.items())#it display all items means all keys with their values
print(student.keys())#keys ko display krta hai
print(student.values())#ye keys ki sari values display krata hai
print(student.pop("grade") )        # Removes and returns 'A'
print(student.pop("city") )  
student.update({"name":"uzair ali sheikh"}) #updates the dictionary
print(student.get("marks"))#marks ki valus get kr ky print kra si without removing it
print(student.get(0,"CGPA"))#ye isliay istemal hoga agr 0 exists nhi krta to CGPA print krao nechy valid example deta ha bhai
print(student.get(9))#agr koi key exists nhi kkrti tu output None aata hai
print(student.get("CGPA")) 
#lala ye dono uper nechy wly same output daiga laikin dono ka ik farq ha 
#agr get waly ma ghlat likho wo ouput NONE deyga jab ky square bracket wala ERROR chory ga
print(student["CGPA"])
student.popitem()#last wali inserted values or keys ko delete krdaita hai
student2.clear()#sari dictionary ki keys or values  ko remove kr daita hai
print(student2)
studentcopy = student.copy() #ik dictionary ki shallow copy bnadeta hai
print(studentcopy)
student.setdefault("city", "Rawalpindi")#dictionary ma new keys and valuse add krata hai
toppers = ['UZAIR', 'MOEED', 'ALI']
d = dict.fromkeys(toppers, 1000) # Ek nayi dictionary banata hai aur sari keys ki same value rakhta ha
print(d) 

print(student)
