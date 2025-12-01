from fastapi import FastAPI, Depends, Body, HTTPException
from datetime import datetime
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse, Response

app = FastAPI()

def get_db():
    return HTMLResponse

@app.get("/")
def main():
    return FileResponse("public/main")
