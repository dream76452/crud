from fastapi import FastAPI, BackgroundTasks
import uvicorn
def bg():
    for i in range(100000001):
        if i==100000000:
            return str(i)
def send():
    with open("file.txt","w") as f:
        f.write(bg())
app=FastAPI()
@app.post("/send")
def task(bg:BackgroundTasks):
    bg.add_task(send)
    return "Task has been added"
if __name__=="__main__":
    uvicorn.run("main:app")