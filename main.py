from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def greet():
  print('on server')
  return "on client"