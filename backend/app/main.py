from fastapi import FastAPI
#from app.routes import guest_route

app = FastAPI()

#app.include_router()

@app.get("/")
def read_root():
    return {"Hello": "World"}