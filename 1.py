S = input("Fayl nomini Kiriting:")

try:
    with open(S, "w") as f:
        pass 
    print(True)
except:
    print(False)