from fastapi import FastAPI
from generator.data_generator import generate_test_data

app = FastAPI()

@app.get('/')
def root():
    return {"message": "Automated Test Data Generator Backend"}

@app.get('/generate')
def generate(count: int = 10):
    return generate_test_data(count)
