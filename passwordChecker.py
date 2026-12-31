
password = input("Enter your password:")

has_capital = ["A","B","C","D","E","F","G","H","I","J","k","L","M","N","O",
                   "P","Q","R","S","T","U","V","W","X","Y","Z"]
has_digits = [1,2,3,4,5,6,7,8,9,0]
has_symbol = ["!","@","#","$","%","&","*"]
    
def check_password(password):

    score = 0
    updated_score = 0
    if len(password) >= 8:
        if password in has_capital :
            score =+1
        else:
            print("Must have one capital")
        if password in has_digits:
            score =+1
        else:
            print("must have one digit ")
        if password in has_symbol:
            score =+ 1
        else:
            print("Must have one symbol")
    else:
        print("Must be at least 8 character long")

    print(f"{score}")

print(check_password(password))
