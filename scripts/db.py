from sqlalchemy import create_engine
from sqlalchemy import text

DATABASE_URL = (
    "postgresql://r0n01gu:"
    "@localhost:5432/employee_db"
    "?gssencmode=disable"
)

engine = create_engine(DATABASE_URL)


