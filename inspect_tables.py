from sqlalchemy import inspect

from app.database.connection import engine


inspector = inspect(engine)

tables = inspector.get_table_names()

print("Available tables:")

for table in tables:
    print(table)
