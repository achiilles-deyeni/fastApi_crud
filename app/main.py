from fastapi import FastAPI
from . import models, database
from .routes import students, courses

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="FastAPI CRUD Example")

app.include_router(students.router)
app.include_router(courses.router)
