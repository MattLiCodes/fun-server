import fastapi
import uvicorn
import os
from dotenv import load_dotenv
load_dotenv()

app = fastapi.FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}

@app.get("/how/{how_cool}")
def how_cool_is_my_gf(how_cool: int):
    final_message = ""
    final_message += "My CHOFI is "
    for i in range(how_cool):
        final_message += "very "
    final_message += "cool!"
    return {"message": final_message}

if __name__ == "__main__":
    uvicorn.run(app, port=int(os.getenv("PORT")))