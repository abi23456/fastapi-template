from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uuid

app = FastAPI()

# Mount static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# Jinja templates folder
templates = Jinja2Templates(directory="templates")

# Temporary in-memory DB
url_db = {}

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "short_url": None})

@app.post("/shorten", response_class=HTMLResponse)
async def shorten_url(request: Request, original_url: str = Form(...)):
    short_id = str(uuid.uuid4())[:6]
    url_db[short_id] = original_url
    short_url = f"http://127.0.0.1:8000/{short_id}"
    return templates.TemplateResponse("index.html", {"request": request, "short_url": short_url})

@app.get("/{short_id}")
async def redirect_url(short_id: str):
    if short_id in url_db:
        return RedirectResponse(url_db[short_id])
    return {"error": "URL not found"}
