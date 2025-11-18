file = open("sher.txt", mode="x")
for number, line in enumerate(f, start=1):
        print(f"{number}: {line.strip()}")

