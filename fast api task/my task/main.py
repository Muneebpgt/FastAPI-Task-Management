from fastapi import FastAPI
from routes.tasks import router as task_router
from database.database import create_table
app = FastAPI()
create_table()
app.include_router(task_router)

@app.get("/")
def home():
    return {"message": "Welcome to Task Manager API"}