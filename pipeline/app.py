from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3

app = FastAPI()
class Post(BaseModel):
    user_id: int
    post_id: int
    title: str
    body: str
conn = sqlite3.connect("posts.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS posts (
    user_id INTEGER,
    post_id INTEGER PRIMARY KEY,
    title TEXT,
    body TEXT
)
""")
conn.commit()
@app.get("/api/getdetls")
def getDetails():
    return "get the details of mrecw aiml dept"
@app.post("/api/addpost")
def addPost(post: Post):
    try:
        cursor.execute(
            "INSERT INTO posts (user_id, post_id, title, body) VALUES (?, ?, ?, ?)",
            (post.user_id, post.post_id, post.title, post.body)
        )
        conn.commit()
        return {"message": "Post details added successfully."}
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Post with this ID already exists.")
@app.get("/api/viewpost/{post_id}")
def viewPost(post_id: int):
    cursor.execute("SELECT user_id, post_id, title, body FROM posts WHERE post_id = ?", (post_id,))
    row = cursor.fetchone()
    if row:
        return {
            "user_id": row[0],
            "post_id": row[1],
            "title": row[2],
            "body": row[3]
        }
    else:
        return "No from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3

app = FastAPI()

# --- Define Pydantic model ---
class Post(BaseModel):
    user_id: int
    post_id: int
    title: str
    body: str

# --- Setup SQLite database ---
conn = sqlite3.connect("posts.db", check_same_thread=False)
cursor = conn.cursor()

# --- Create table if not exists ---
cursor.execute("""
CREATE TABLE IF NOT EXISTS posts (
    user_id INTEGER,
    post_id INTEGER PRIMARY KEY,
    title TEXT,
    body TEXT
)
""")
conn.commit()

# --- GET endpoint ---
@app.get("/api/getdetls")
def getDetails():
    return "get the details of mrecw aiml dept"

# --- POST endpoint to add a post ---
@app.post("/api/addpost")
def addPost(post: Post):
    try:
        cursor.execute(
            "INSERT INTO posts (user_id, post_id, title, body) VALUES (?, ?, ?, ?)",
            (post.user_id, post.post_id, post.title, post.body)
        )
        conn.commit()
        return {"message": "Post details added successfully."}
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Post with this ID already exists.")

# --- GET endpoint to view a post by post_id ---
@app.get("/api/viewpost/{post_id}")
def viewPost(post_id: int):
    cursor.execute("SELECT user_id, post_id, title, body FROM posts WHERE post_id = ?", (post_id,))
    row = cursor.fetchone()
    if row:
        return {
            "user_id": row[0],
            "post_id": row[1],
            "title": row[2],
            "body": row[3]
        }
    else:
        return "No found post records"