import asyncio

from fastapi import FastAPI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

from routes import POST, GET
from utils.migrations import create_tables

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)


app.include_router(POST.router)
app.include_router(GET.router)



if __name__ == "__main__":
    #asyncio.run(create_tables())
    uvicorn.run(app, host="0.0.0.0")