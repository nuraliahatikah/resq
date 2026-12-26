from database import (
    DATABASE_URL_UNPOOLED,
    Base,
    create_database_engine,
    engine,
)
import models


print("Creating RESQ database tables...")

schema_engine = (
    create_database_engine(DATABASE_URL_UNPOOLED)
    if DATABASE_URL_UNPOOLED
    else engine
)
try:
    Base.metadata.create_all(bind=schema_engine)
finally:
    if schema_engine is not engine:
        schema_engine.dispose()

print("RESQ database tables created successfully!")