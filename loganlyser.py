try:
    with open ("auth.log", encoding="utf-8") as file:
        print(file.read())
        for i in file:
            if i in "Failed password":
                ]
        

except FileNotFoundError:
    print("File Not Found")
