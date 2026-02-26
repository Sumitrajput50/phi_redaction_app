from faker import Faker

fake = Faker()

def generate_fake(entity_type):
    if entity_type == "PERSON":
        return fake.name()
    elif entity_type == "PHONE_NUMBER":
        return fake.phone_number()
    elif entity_type == "EMAIL_ADDRESS":
        return fake.email()
    elif entity_type == "DATE_TIME":
        return str(fake.date())
    else:
        return f"<{entity_type}>"