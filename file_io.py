with open("sample.txt","w") as f:
    for i in range(1,11):
        f.write("this is line {i} of my file\n")

with open("sample.txt","r") as f:
    lines = f.readlines()
print("lines:",len(lines))
print("words:",sum(len(l.split()) for l in lines))

with open("sample.txt","a") as f:
    f.write("appended line\n")

with open("sample.txt","r") as f:
    for num , line in enumerate(f,1):
        print(num,line.strip())

with open("sample.txt","r") as f:
    print(repr(f.readline()))
    print(len(f.readlines()))
with open("sample.txt","r") as f:
    print(len(f.read()))
