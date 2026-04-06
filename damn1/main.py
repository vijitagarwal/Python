from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from logic import inspect_url  # <--- UNCOMMENTED AND READY

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/scan")
async def scan(request: Request, url: str = Form(...)):
    # Now this function returns a dictionary that the HTML can use
    results = inspect_url(url) 
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "results": results,
        "url": url
    })