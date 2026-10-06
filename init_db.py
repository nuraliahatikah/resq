from database import Base, engine
import models


print("Creating RESQ database tables...")

Base.metadata.create_all(bind=engine)

print("RESQ database tables created successfully!")