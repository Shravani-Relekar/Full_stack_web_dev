from fastapi import FastAPI


app=FastAPI(title="My FastAPI Backend", description="A simple FastAPI backend with greeting endpoints.", version="1.0.0")

@app.get("/status")
def get_status():
    return {"status": "running"}

@app.get("/get")
def get_data(query: str = "SELECT * FROM users"):
   
    return {"query": query, "data": [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]}