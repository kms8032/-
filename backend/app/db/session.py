import os
from typing import Generator

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session


# 로컬/개발 환경에서는 .env파일에서 환경변수를 불러오고,
# Docker 환경에서는 이미 환경 변수가 주입되며 있으므로 그대로 사용
load_dotenv(override=False)

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL environment variable is not set.")

# PostgreSQL용 동기 방식 SQLAlchemy 엔진 생성
# pool_pre_ping 옵션은 컨테이너 재시작 등으로 연결이 끊긴 경우
# 오래된 연결을 미리 확인하여 문제를 줄이는 데 도움을 줌
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

# 데이터베이스 세션 생성을 위한 팩토리
# 그 엔진을 바타응로 실제 작업용 세션을 만드는 공장
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, class_=Session)
Base = declarative_base()

def get_db() -> Generator[Session, None, None]:
    """데이터베이스 세션을 생성하고 반환하고, 사용이 끝나면 자동으로 닫는 FastAPI 의존성 함수"""
    db = SessionLocal() # 실제 쿼리 작업에 쓰는 세션
    try:
        yield db
    finally:
        db.close()


