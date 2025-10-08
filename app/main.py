from fastapi import FastAPI
from app.routes import users, properties, tasks, chat

app = FastAPI(title="PropIA - Backend")

app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(properties.router, prefix="/properties", tags=["Properties"])
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])
app.include_router(chat.router, prefix="/chat", tags=["Chat"])

@app.get("/")
def root():
    return {"message": "PropIA Backend Running 🚀"}