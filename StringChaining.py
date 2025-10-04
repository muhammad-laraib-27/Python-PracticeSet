Letters = '''Dear <|Name|>
You are selected.
<|date|>'''

name = input("Enter your name:")
print(Letters.replace("<|Name|>",f"name").replace("<|date|>", "21 september,2030"))
