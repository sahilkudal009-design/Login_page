from fastapi import FastAPI
from database import SessionLocal, engine
import models, schemas, auth
from jose import jwt

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Backend Intern Task")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from fastapi import Depends


@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(models.User) \
        .filter(models.User.username == user.username) \
        .first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists"
        )

    hashed = auth.hash_password(user.password)

    db_user = models.User(
        username=user.username,
        password=hashed,
        role="user"
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return {"message": "User registered successfully"}


@app.post("/login")
def login(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter_by(username=user.username).first()
    if not db_user or not auth.verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = auth.create_token({"user_id": db_user.id})
    return {"access_token": token}


@app.post("/tasks")
def create_task(task: schemas.TaskCreate, token: str, db: Session = Depends(get_db)):
    payload = jwt.decode(token, auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
    new_task = models.Task(title=task.title, owner_id=payload["user_id"])
    db.add(new_task)
    db.commit()
    return {"message": "Task created"}


@app.get("/tasks")
def get_tasks(token: str, db: Session = Depends(get_db)):
    payload = jwt.decode(token, auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
    tasks = db.query(models.Task).filter_by(owner_id=payload["user_id"]).all()
    return tasks
