name = input("Fayl nomini kiriting:")
N = int(input("N: "))

with open(name, "w") as f:
    for i in range(1, N+1):
        if i // 2 == 0:
            f.write(str(i) + "\n")
