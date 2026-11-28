

password = input("enter your password")





def check_password(password):
    symbol = "!@#$%^&*()_+"

    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False
    

    for ch in password:
        if ch.isupper():
            has_upper = True

        elif ch.islower():
            has_lower = True

        elif ch.isdigit():
            has_digit = True
        elif ch in symbol:
            has_symbol = True


    score = 0
    missing = []
    
    if len(password) >= 8:
        score = score + 1
    else:
        missing.append("not 8 characters long")

    if has_upper:
        score = score + 1
    else:
        missing.append("no uppercase")
    if has_lower:
        score = score + 1
    else:
        missing.append("no lower case")
    if has_symbol:
        score = score + 1
    else:
        missing.append("no symbol")
    if has_digit:
        score = score + 1
    else:
        missing.append("no digit")


    return score,missing

def get_strength(score):
    if score == 5:
        return "strong"
    elif score >=3:
        return "Medium"
    else:
        return "weak"

score, missing = check_password(password)
strength = get_strength(score)

print(f"score:{score}")
print(f"strength:{strength}")
print(f"missing:",",".join(missing))


