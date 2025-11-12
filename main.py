from fastapi import FastAPI
from db import test_connection,engine,Base
from models import Employee
from routes.employee import router as employee_router

app=FastAPI()


#testing connection

test_connection()
Base.metadata.create_all(bind=engine)

@app.get('/hello')
async def get_response():
    return {"status":"It is working"}

app.include_router(employee_router, prefix="/api")