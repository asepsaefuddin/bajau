from fastapi import FastAPI
from agent import UIAgent

app = FastAPI()

agent = UIAgent()


@app.post("/ask")
def ask(data: dict):

    query = data.get("query")

    result = agent.run(query)

    return result