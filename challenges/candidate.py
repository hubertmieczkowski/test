
experience = 5
languages = ["python", "typescript", "javascript", "java"]
contractType = "b2b"


if experience >= 2 and "python" in languages and "java" in languages:
    if contractType == "b2b" or contractType == "employmrnt":
        print("spełniasz nasze warunki")
    else:
        print("wypierpapier")
else:
    print("wypierdalaj")
