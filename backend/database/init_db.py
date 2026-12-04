from backend.database.connection import Base, engine
from backend.database.models import Document


def initialize_database():
    Base.metadata.create_all(bind=engine)
    print("Database initialized successfully!")


if __name__ == "__main__":
    initialize_database()