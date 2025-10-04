class programmer:
    company = "Microsoft"
    def __init__(self, name, salary, language):
        self.salary = salary
        self.name = name
        self.language = language


p = programmer("Laraib", 120000000, "JAva")
print(f"Welcome {p.name}. Your lanuguage is {p.language}. Your salary is {p.salary}.")