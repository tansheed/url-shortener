import os
from sqlalchemy import create_engine,text
# from dotenv import load_dotenv

# load_dotenv()



development = False   # put false before commiting

if development:
    engine = create_engine("sqlite+pysqlite:///url_db.db")

else:
    DATABASE_URL = os.environ["TURSO_DATABASE_URL"]
    AUTH_TOKEN = os.environ["TURSO_AUTH_TOKEN"]
    engine = create_engine(
        f"sqlite+libsql://{DATABASE_URL.removeprefix('libsql://')}?secure=true",
        connect_args={
            "auth_token": AUTH_TOKEN
        }
    )

# DB creator
with engine.begin() as conn:
    conn.execute(text("CREATE TABLE IF NOT EXISTS url (id INTEGER PRIMARY KEY AUTOINCREMENT, link VARCHAR(2048) NOT NULL UNIQUE)"))

def store_URL(url : str):
    with engine.begin() as conn:
        conn.execute(text("""INSERT INTO url (link) VALUES (:url)"""),{"url":url})
        out = conn.execute(text("""SELECT id FROM url WHERE link = :url"""),{"url": url})
        return out.scalar()

def check(url : str, option : int): # returns if it exists or not
    with engine.begin() as conn:
        result = conn.execute(text(""" SELECT id FROM url WHERE link = :url"""),{"url":url})
        if option == 0:
            return result.scalar()
        return result.scalar() is not None

    
def og_url(id : int):
    with engine.begin() as conn:
        out = conn.execute(text("SELECT link FROM url WHERE id = :id"),{"id" : id})
        return out.scalar()


def destroy_db():
    with engine.begin() as conn:
        conn.execute(text("""DELETE FROM url;
        """))
        conn.execute(text("""DELETE FROM sqlite_sequence where name = "url" """))
        return {"message":"Congratulationss!! You just destroyed your DB"}
# boiler plate
# def (url : str):
#     with engine.begin() as conn:
#         conn.execute(text(""" """))
