from fastapi import FastAPI
import dbhandler as db
import base62
from pathlib import Path
from pydantic import Field
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "static"/"index.html")

def urlshortener(url : str):
    if (db.check(url,1)):
        rawid = db.check(url,0)
    else:
        rawid = db.store_URL(url)

    return base62.encode(rawid)
    
def retrieveurl(url : int):
    return db.og_url(base62.decode(url))  # should pass a decoded url(Shorter one) , which should be the raw ID db.


@app.post("/shorten")
def shorterner_base62(org_url : str = Field(pattern = "^$")):
    response = urlshortener(org_url)
    #response = {"message":"shorten API working well","url":org_url}
    return {"response":response}

@app.get("/retrieve")
def retrieve_url(short_url : str):
    response = retrieveurl(short_url)
    if response is None:
        return {"message":"Cant find your link"}

    #response = {"message":"retieve API working well","url":response}
    return{"response":response}

@app.delete("/bigredbutton")
def destorydb(confirmation : bool):
    if confirmation:
        db.destroy_db()
        return {"message":"Mission Failed, Well get it next time!","Music":"SAD"}
    else:
        return {"message":"Crisis averted! Good job agent 007"}
