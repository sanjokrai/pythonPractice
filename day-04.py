expens = []


def category_total(expens):
    total = {}
    for i in expens:
        cate = i["category"]
        total[cate]= total.get(cate,0) + i["amount"]
    return total

while True:
    print("""
        1.Add expense
        2.View all expenses
        3.View total per category
        4.Quit
          """)
    choice = int(input("Choose:"))
    
    if choice == 1 :
        category = input("category:")
        Descrip = input("Description:")
        amount = int(input("Amount:"))
        expens.append({"category":category,"description":Descrip,"amount":amount})


    elif choice == 2:
        for i in expens:
            print(i["category"],i["amount"])
    
    elif choice == 3:
        total = category_total(expens)
        
        for cate,amt in total.items():
            print(f"{cate}:{amt}")
        print(f"total:rs {sum(total.values())}")

        
    elif choice == 4:
        break 
    else:
        print("invalid choice")




