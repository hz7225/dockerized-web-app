from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
import time
import os

# Database connection settings
DB_USER = os.environ.get("POSTGRES_USER", "user")
DB_NAME = os.environ.get("POSTGRES_DB", "mydatabase")
DB_HOST = "db"  # The service name in docker-compose

# Retry connecting to the database
for i in range(10):
    try:
        #engine = create_engine(f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}")
        engine = create_engine(f"postgresql://{DB_USER}@{DB_HOST}/{DB_NAME}")
        engine.connect()
        break
    except Exception as e:
        print(f"Could not connect to database: {e}, retrying in 5 seconds...")
        time.sleep(5)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Models
class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    names = relationship("Name", back_populates="department")

class Name(Base):
    __tablename__ = "names"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="names")

Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS configuration
origins = [
    "http://localhost",
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class NameBase(BaseModel):
    name: str
    department_id: int

class NameCreate(NameBase):
    pass

class NameModel(NameBase):
    id: int

    class Config:
        orm_mode = True

class DepartmentBase(BaseModel):
    name: str

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentModel(DepartmentBase):
    id: int
    names: list[NameModel] = []

    class Config:
        orm_mode = True

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Department Endpoints ---
@app.post("/departments/", response_model=DepartmentModel)
def create_department(department: DepartmentCreate, db: SessionLocal = Depends(get_db)):
    db_department = Department(name=department.name)
    db.add(db_department)
    db.commit()
    db.refresh(db_department)
    return db_department

@app.get("/departments/", response_model=list[DepartmentModel])
def read_departments(skip: int = 0, limit: int = 100, db: SessionLocal = Depends(get_db)):
    departments = db.query(Department).offset(skip).limit(limit).all()
    return departments

@app.get("/departments/{department_id}", response_model=DepartmentModel)
def read_department(department_id: int, db: SessionLocal = Depends(get_db)):
    db_department = db.query(Department).filter(Department.id == department_id).first()
    if db_department is None:
        raise HTTPException(status_code=404, detail="Department not found")
    return db_department

@app.put("/departments/{department_id}", response_model=DepartmentModel)
def update_department(department_id: int, department: DepartmentCreate, db: SessionLocal = Depends(get_db)):
    db_department = db.query(Department).filter(Department.id == department_id).first()
    if db_department is None:
        raise HTTPException(status_code=404, detail="Department not found")
    db_department.name = department.name
    db.commit()
    db.refresh(db_department)
    return db_department

@app.delete("/departments/{department_id}", response_model=DepartmentModel)
def delete_department(department_id: int, db: SessionLocal = Depends(get_db)):
    db_department = db.query(Department).filter(Department.id == department_id).first()
    if db_department is None:
        raise HTTPException(status_code=404, detail="Department not found")
    db.delete(db_department)
    db.commit()
    return db_department

# --- Name Endpoints ---
@app.post("/names/", response_model=NameModel)
def create_name(name: NameCreate, db: SessionLocal = Depends(get_db)):
    db_name = Name(**name.dict())
    db.add(db_name)
    db.commit()
    db.refresh(db_name)
    return db_name

@app.get("/names/", response_model=list[NameModel])
def read_names(skip: int = 0, limit: int = 100, db: SessionLocal = Depends(get_db)):
    names = db.query(Name).offset(skip).limit(limit).all()
    return names

@app.get("/names/{name_id}", response_model=NameModel)
def read_name(name_id: int, db: SessionLocal = Depends(get_db)):
    db_name = db.query(Name).filter(Name.id == name_id).first()
    if db_name is None:
        raise HTTPException(status_code=404, detail="Name not found")
    return db_name

@app.put("/names/{name_id}", response_model=NameModel)
def update_name(name_id: int, name: NameCreate, db: SessionLocal = Depends(get_db)):
    db_name = db.query(Name).filter(Name.id == name_id).first()
    if db_name is None:
        raise HTTPException(status_code=404, detail="Name not found")
    for var, value in vars(name).items():
        setattr(db_name, var, value) if value else None
    db.commit()
    db.refresh(db_name)
    return db_name

@app.delete("/names/{name_id}", response_model=NameModel)
def delete_name(name_id: int, db: SessionLocal = Depends(get_db)):
    db_name = db.query(Name).filter(Name.id == name_id).first()
    if db_name is None:
        raise HTTPException(status_code=404, detail="Name not found")
    db.delete(db_name)
    db.commit()
    return db_name
