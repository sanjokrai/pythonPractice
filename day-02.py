contacts = {}

user = int(input("How many user you want to add:"))

for i in range (user):

    name = input("name:")
    num = int(input("phone number:"))
    contacts[name] = num

for name,num in contacts.items():
    print(f"{name}:{num}")

search = input("search name:").lower()
    

if search in contacts:
    print(f"{search} number is {contacts[search]}")
else:
    print("Not found")

