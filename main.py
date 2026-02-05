from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from middleware import register_middleware
from background_tasks import router as bg_router

from database import SessionLocal, engine, Base
from models import User
from schemas import UserCreate, UserResponse


app = FastAPI(
    title="FastAPI Demo Backend",
    description="Simple FastAPI project to demonstrate core features",
    version="1.0.0"
)

# Register middleware
register_middleware(app)

# Include background task routes
app.include_router(bg_router)

# Create database tables
Base.metadata.create_all(bind=engine)


# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "FastAPI demo backend is running"}


# Create user
@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(name=user.name, email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


# Get all users
@app.get("/users", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()
