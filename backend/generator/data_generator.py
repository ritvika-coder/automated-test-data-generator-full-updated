from faker import Faker

fake = Faker()

def generate_test_data(count=10):
    data = []
    for _ in range(count):
        data.append({
            "name": fake.name(),
            "email": fake.email(),
            "date": fake.date(),
            "amount": fake.random_number(digits=5)
        })
    return data
