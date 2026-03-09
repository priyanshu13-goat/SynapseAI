from fastapi import FastAPI

app = FastAPI(title="Synapse AI API")

@app.get("/")
def root():
    return {"message": "Synapse AI API running"}