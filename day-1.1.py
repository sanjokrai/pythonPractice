items =[]

times = int(input("How many items:"))

for i in range(times):
    user = input("Item:")
    items.append(user)
print(f"Your List :{items}")
print(len(items))

for i, user in enumerate(items,1):
    print(f"{i}, {user}")

