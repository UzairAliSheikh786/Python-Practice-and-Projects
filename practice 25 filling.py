with open("myfiler.txt", "r") as file: #reading file
    content = file.read() 
    print(content)

with open("myfiler.txt", "w") as file: #writing file
    file.write("This is a test file.\nPython is awesome!")

with open("myfiler.txt", "a") as file: #appending file
    file.write("This is a test file.\nPython is awesome!")
    print(content)
with open("myfiler.txt", "r") as file: #reading line by line in file
    for line in file:
     print(line.strip())


f=open("fillings file.txt")
lines=f.readlines()    #reading line by line in file
print(lines,type(lines))
line1=f.readlines()
print(line1, type(line1))

line2=f.readlines()
print(line2, type(line2))

   
#ooper wla or nechy wala code same hai laikin uper wly ma readlines likha tbhi sari lines chli jb
#nechy wly ma readline likhi tbhi ik line hi print hooiy


f = open("fillings file.txt")

line1 = f.readline()
print(line1, type(line1))

line2 = f.readline()
print(line2, type(line2))


#ALTERNATE METHOD

f = open("fillings file.txt")

lines = f.readlines()
line1 = lines[0]
line2 = lines[1]

print(line1, type(line1))
print(line2, type(line2))



#BY USING LOOP

line=f.readline()
while(line!=""):
    print(line)
    line=f.readline()
f.close()