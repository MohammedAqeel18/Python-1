with open ("notes.txt", "w")as f:
    f.write("Python is a easy language")

with open("notes.txt" , "r") as f:
    content = f.read()
    print(content)