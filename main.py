from fastapi import FastAPI

from database import engine, Base
import models

app = FastAPI()

Base.metadata.create_all(bind=engine)


# - base.metada contains information about your ORM models' tables.
# - create_all() creates tables that don't already exist.
# - bind=engine tells SQLAlchemy which database to use.

# ==== important notes ====

# - create_all() does not automatically modify existing tables when you add or change model columns.
# - fro schema changes, use database migrations, commonly with alembic.
# - for example : if your existing students table doesn't have a course colimn, changing models.py alone will n ot add that column.
