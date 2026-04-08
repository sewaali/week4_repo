from db import engine
from models import metadata
#from app.db import engine
#from app.models import metadata

metadata.create_all(engine)
#python app/main.py
