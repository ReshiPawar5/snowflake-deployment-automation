with open ("dummy.txt","w") as f:
    content = f.write("this line has been added via append")

with open ("dummy.txt","r") as d:
    abc = d.read()
    print (abc)

