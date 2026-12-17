from fastapi import FastAPI
from fastapi.responses import HTMLResponse
app = FastAPI()

posts = [
    {
        'title':"Its mee",
        "content":" Do you want to know about mee??",
        "author":"MR.random"
    },
    {
        'title':"Something Else",
        "content":"Nothing on my side, you tell me about yourself!!",
        "author":"osho from meesho"
    }

]

@app.get("/",response_class=HTMLResponse, include_in_schema=False)
def home(   ):
    return f"<h1>Title goes here</h1>"


@app.get("/apis/post")
def dispaly():
    return posts