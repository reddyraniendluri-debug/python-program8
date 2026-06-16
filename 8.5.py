file_path="Example.txt"
with open(file_path,"w")as file:
    file.write("Hello,World!")
with open(file_path,"r")as file:
    content=file.read()
    print("file content:",content)
