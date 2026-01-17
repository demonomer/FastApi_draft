from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from sqlalchemy import Column, String, Integer, create_engine
from sqlalchemy.orm import sessionmaker, Session, declarative_base
import os, secrets

# 1. Получаем путь к папке, где лежит основной скрипт main.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# 2. Определяем путь к папке data относительно main.py
# В Docker это будет /app/data, в Windows - папка проекта/data
DB_DIR = os.path.join(BASE_DIR, "data")
# 3. Создаем папку, если её нет
os.makedirs(DB_DIR, exist_ok=True)
# 4. Формируем путь к БД (три слэша для относительного пути в SQLite)
# DB_URL = f"sqlite:///./data/todo.db"
# или через абсолютный путь (самый надежный вариант):
DB_URL = f"sqlite:///{os.path.join(DB_DIR, 'todo.db')}"

# create an Engine object to establishes connectivity to a database:
engine = create_engine(DB_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class URLMap(Base):
    __tablename__ = "urls"
    short_id = Column(String, primary_key=True, index=True)
    full_url = Column(String)
    clicks = Column(Integer)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Shorten URL Service")

SHORTEN_URL_LEN = 6

class URLCreate(BaseModel):
    url: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/shorten")
def shorten_url(data: URLCreate, db: Session = Depends(get_db)):
    while True:
        # генерим случайный корректный идентификатор
        short_id = secrets.token_urlsafe(SHORTEN_URL_LEN)
        # проверяем, существует ли такой идентификатор в базе данных
        existing_url = db.query(URLMap).filter(URLMap.short_id == short_id).first()
        if not existing_url:
            break
    db_url = URLMap(short_id=short_id, full_url=data.url, clicks=0)
    db.add(db_url)
    db.commit()
    return {"short_id": short_id, "short_url": f"/{short_id}"}


@app.get("/{short_id}")
def redirect_to_full(short_id: str, db: Session = Depends(get_db)):
    db_url = db.query(URLMap).filter(URLMap.short_id == short_id).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")

    # Увеличиваем счетчик кликов
    db_url.clicks = (db_url.clicks or 0) + 1
    db.commit()

    target_url = db_url.full_url

    # ПРОВЕРКА: Если URL не абсолютный, делаем его абсолютным
    if not target_url.startswith(("http://", "https://")):
        target_url = f"http://{target_url}"

    return RedirectResponse(url=target_url)

@app.get("/stats/{short_id}")
def get_stats(short_id: str, db: Session = Depends(get_db)):
    # возвращает файл JSON с информацией о полном URL
    db_url = db.query(URLMap).filter(URLMap.short_id == short_id).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    return {"short_id": db_url.short_id, "full_url": db_url.full_url, "clicks": db_url.clicks}

