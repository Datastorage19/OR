# backend/app/db.py
import os
from sqlmodel import SQLModel, Session, create_engine
from pathlib import Path

# อ่านจาก Environment ของ Render (ถ้าไม่ตั้งไว้จะตกไปใช้ SQLite ชั่วคราว)
env_db_url = os.getenv("DATABASE_URL", "")

# ถ้ามี DATABASE_URL แต่เป็น PostgreSQL และเชื่อมต่อไม่ได้ ให้ใช้ SQLite แทน
# สำหรับ development ใช้ SQLite เสมอ (เร็วกว่าและไม่ต้อง setup database server)
if env_db_url and env_db_url.startswith("postgres"):
    # ตรวจสอบว่าเป็น production environment หรือไม่
    # ถ้าไม่ใช่ production ให้ใช้ SQLite
    is_production = os.getenv("ENVIRONMENT", "").lower() == "production"
    if not is_production:
        print("⚠️  Using SQLite for local development (PostgreSQL URL detected but not in production)")
        DATABASE_URL = "sqlite:///./data/logistics.db"
    else:
        DATABASE_URL = env_db_url
else:
    # ใช้ SQLite เป็น default
    DATABASE_URL = env_db_url if env_db_url else "sqlite:///./data/logistics.db"

# สร้าง directory data/ ถ้ายังไม่มี (สำหรับ SQLite)
if DATABASE_URL.startswith("sqlite"):
    db_path = Path("./data")
    db_path.mkdir(exist_ok=True)
    
    # ใช้ SQLite connection string ที่ถูกต้อง
    if not DATABASE_URL.startswith("sqlite:///"):
        DATABASE_URL = "sqlite:///./data/logistics.db"
    
    # สำหรับ SQLite ไม่ต้องใช้ pool_pre_ping
    engine = create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False})
    print(f"✅ Using SQLite database: {DATABASE_URL}")
else:
    # สำหรับ PostgreSQL ใช้ pool_pre_ping เพื่อกัน stale connection
    engine = create_engine(DATABASE_URL, echo=False, pool_pre_ping=True)
    print(f"✅ Using PostgreSQL database")

def init_db() -> None:
    global engine
    try:
        # สร้างตารางตาม models ที่ประกาศในโปรเจกต์
        SQLModel.metadata.create_all(engine)
        print("✅ Database tables created successfully")
    except Exception as e:
        print(f"❌ Database initialization error: {e}")
        # ถ้าเชื่อมต่อ PostgreSQL ไม่ได้ ให้ fallback ไปใช้ SQLite
        if not DATABASE_URL.startswith("sqlite"):
            print("⚠️  PostgreSQL connection failed, falling back to SQLite...")
            db_path = Path("./data")
            db_path.mkdir(exist_ok=True)
            fallback_url = "sqlite:///./data/logistics.db"
            engine = create_engine(fallback_url, echo=False, connect_args={"check_same_thread": False})
            SQLModel.metadata.create_all(engine)
            print("✅ SQLite database initialized successfully")
        else:
            raise

def get_session():
    # Dependency สำหรับ FastAPI routes
    with Session(engine) as session:
        yield session
