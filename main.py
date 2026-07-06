from fastapi import FastAPI
from api.routes import router
app = FastAPI(title="voyager-ai")

app.include_router(router)
