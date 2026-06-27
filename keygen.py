import random
import string

def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits

    short_code = "".join(random.choice(characters) for _ in range(length))
    return short_code

print("Generated test codes: ")
for _ in range(3):
    print(generate_short_code())