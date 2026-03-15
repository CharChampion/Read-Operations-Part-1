file = open("demo.txt", "r")
print(file.read(14))
print(file.readline())
for line in file.readline():
    print(line)

file.readlines()
file.close()