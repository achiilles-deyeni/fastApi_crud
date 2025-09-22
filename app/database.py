from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import mysql.connector

# Database connection details
host = 'localhost'
db   = 'school_db'  # Your database name
user = 'root'       # Your MySQL username
password = '@Chiloo69'  # Your MySQL password

# URL-encode the password for SQLAlchemy connection string
DATABASE_URL = f"mysql+mysqlconnector://{user}:%40Chiloo69@{host}:3306/{db}"

# Create SQLAlchemy engine and session
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Direct MySQL connector connection (if needed)
conn = mysql.connector.connect(
    host=host,
    user=user,
    password=password,
    database=db
)