from fastapi import FastAPI
from app.api.routes import auth, user, item
from app.core.db import Base, engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="SOLID FastAPI Backend with ORM")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(item.router, prefix="/items", tags=["Items"])
