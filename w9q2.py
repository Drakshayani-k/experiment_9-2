#24331A05D4
#Implementing seek(), tell() and flush() methods
f=open('write2.txt','w+')
print("The position at first:",f.tell())
f.write("Hii!!!")
print("The position after writing Hii!!!:",f.tell())
f.write("\nThis is about Python file handling\n")
f.flush()
lines=["This is about writes lines.\n","This is the end."]
f.writelines(lines)
f.seek(3)
content=f.read()
print(content)
print("The new position after seek(3):",f.tell())
f.close()