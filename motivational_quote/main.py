from fastapi import FastAPI
import random

app = FastAPI()


quotes = [
    "Do Good For Others",
    "Believe you can and you're halfway there.",
    "With great power comes great responsibility.",
    "Life is what happens to us while we are making other plans.",
    "Life isn’t about finding yourself. Life is about creating yourself.",
    "Doubt kills more dreams than failure ever will."
]

@app.get("/quote")
def read_quote():
    return {"quote": random.choice(quotes)}