from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
import psycopg
from dotenv import load_dotenv
from fastapi import Form

load_dotenv()

app = FastAPI()

templates = Jinja2Templates(directory = "templates")

@app.get("/", response_class = HTMLResponse)
def home(request : Request):
    return templates.TemplateResponse(
        request = request,
        name = "index.html",
    )

def get_db_connection():
    return psycopg.connect(
        host = os.getenv("HOST"),
        dbname = os.getenv("DATABASE_NAME"),
        user = os.getenv("DB_USER"),
        password = os.getenv("PASSWORD"),
        port = os.getenv("PORT"),
        sslrootcert = "ca.pem",
        sslmode = "require"
    )


with get_db_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS pastes(id SERIAL PRIMARY KEY,title VARCHAR(500),content TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);")
        conn.commit()

@app.post("/create", response_class = RedirectResponse)
def insert_data(title : str = Form(...), texts : str = Form(...)):
    # Tells PostgreSQL to send the generated id of new row just after saving the data 
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO pastes(title, content) VALUES (%s, %s) RETURNING id;", (title,texts))
            new_id = cur.fetchone()[0]
            conn.commit()
            
    
    return RedirectResponse(url = f"/paste/{new_id}", status_code = 303)


@app.get("/paste/{paste_id}", response_class = HTMLResponse)
def pasted_data(paste_id: int, request : Request):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT title, content, created_at FROM pastes WHERE id = %s;", (paste_id,))
            paste = cur.fetchone()

    if paste is None:
        raise HTTPException(status_code=404, detail = "Paste not found. Something is messed up.")
    else:
        return templates.TemplateResponse(
            request = request,
            name = "view.html",
            context = {
                "title" : paste[0],
                "content" : paste[1]
            }
        )
            
