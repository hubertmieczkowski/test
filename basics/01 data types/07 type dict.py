
contacts = {
    "Ola" : "ola@example.com",
    "Daniel" : 30,
    "Ania" : "ania@example.com",
}

contacts["Rafał"] = "rafal@example.com"
print(contacts["Ola"])
print(contacts.keys())
print(contacts.values())
print(contacts)


for key in contacts:
    print(key + " " + str(contacts[key]))
