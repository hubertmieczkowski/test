
employee = {
    "name": "Hubert",
    "email": "example@example.pl",
    "rank": "manager",
    "salary": 8000
}

def promote_to_manager(user):
    if user["rank"] == "manager":
        print("Jesteś już managerem")
        return
    
    user["rank"] = "manager"
    user["salary"] *= 1.5

promote_to_manager(employee)
print(employee)