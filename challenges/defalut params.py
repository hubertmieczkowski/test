
def dane(email, country = "Polska", company = "Ltd"):
    return {
        "email": email,
        "country": country,
        "company": company
    }

print(dane("email", "country", "company"))
