from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles

from graph import chatbot

app = FastAPI()

app.mount("/frontend", StaticFiles(directory="../frontend"), name="frontend")

class Message(BaseModel):

    message: str


history = []


@app.post("/chat")

async def chat(msg: Message):

    result = chatbot.invoke({
        "question": msg.message,
        "history": history
    })

    history.extend(result["history"])

    return {
        "response": result["answer"],
        "history": history
    }


@app.get("/", response_class=HTMLResponse)

async def root():

    with open("../frontend/index.html") as f:

        return f.read()

if __name__ == "__main__":
    import uvicorn
    # Run the server on port 8000
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)