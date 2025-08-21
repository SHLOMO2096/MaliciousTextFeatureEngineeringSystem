from fastapi import FastAPI
from maneger import Manager

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/data_proses")
def data_proses():
    data = Manager()
    return data.process_data()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,host="127.0.0.1",port=8000)
