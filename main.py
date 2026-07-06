from fastapi import FastAPI
app = FastAPI(title="voyager-ai")

@app.get("/")
def main():
    return {"message": "Hello World"}
