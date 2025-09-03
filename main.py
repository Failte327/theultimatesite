from fastapi import FastAPI, Request
from starlette.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request):
   return templates.TemplateResponse("index.html", {"request": request, "title": "TC's Ultimate Site"})

@app.get("/daoc-templating")
def daoc_templating_page(request: Request):
   return templates.TemplateResponse(
      "daoc-templating.html", 
      {
         "request": request,
         "title": "TC's Ultimate Site"
      }
   )

@app.get("/age-of-empires-team-generator")
def home(request: Request):
   return templates.TemplateResponse("aoe-2-team-gen.html", {"request": request, "title": "TC's Ultimate Site"})

@app.get("/music")
def home(request: Request):
   return templates.TemplateResponse("music.html", {"request": request, "title": "TC's Ultimate Site"})

@app.get("/dupr-search")
def about(request: Request):
   return templates.TemplateResponse("dupr-search.html", {"request": request, "title": "TC's Ultimate Site"})

@app.get("/about")
def about(request: Request):
   return templates.TemplateResponse("about.html", {"request": request, "title": "TC's Ultimate Site"})