from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/ecommerce_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

# Hàm Dependency cung cấp Session an toàn
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()  # Đảm bảo 100% kết nối được đóng lại sau khi request xong