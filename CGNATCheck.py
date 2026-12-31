while True:
    IP = int(input("Enter an IPV4").split("."))

    private = [10,172,192]
    if IP in private:
        print(f"{IP}  is private  address")
    else if IP == 100:
        print("It is CGNAT IP")
    else:
        print("is public ")
    
    
