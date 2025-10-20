from fastapi import FastAPI
from app.routes import auth, rss, drafts, emails

app = FastAPI()

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(rss.router, prefix="/rss", tags=["rss"])
app.include_router(drafts.router, prefix="/drafts", tags=["drafts"])
app.include_router(emails.router, prefix="/emails", tags=["emails"])

@app.get("/")
def read_root():
    return {"Hello": "World"}
