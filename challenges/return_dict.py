
def create_user(name, contact):
    user = {
        "name" : name,
        "email" : None,
        "phone" : None
    }

    if isinstance(contact, str):
        user["email"] = contact
    elif isinstance(contact, int):
        user["phone"] = contact

    return user

user1 = create_user("Ola", "example@example.pl")
print(user1)
