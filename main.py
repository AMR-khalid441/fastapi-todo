from fastapi import FastAPI
from todo_app.database import engine, Base
from todo_app.routers import todos
import uvicorn

app = FastAPI(title="Todo App")

# create tables (simple demo approach). For production use Alembic migrations.
Base.metadata.create_all(bind=engine)

app.include_router(todos.router)

@app.get("/", tags=["root"])
def root():
    return {"message": "Todo API. Open /docs for interactive docs."}

if __name__ == "__main__":
    # This allows: python main.py
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
