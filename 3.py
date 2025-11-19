name = input("Fayl nomini kiriting: ")
A = float(input("A ni kiriting: "))
D = float(input("D ni kiriting: "))

with open(name, "w") as f: 
    for i in range(10):
        f.write(str(A + i * D) + "\n")