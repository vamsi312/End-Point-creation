from litellm import completion
import uvicorn
from fastapi import FastAPI
import os

app=FastAPI()

api_key=os.getenv("GROQ_API_KEY")
print(api_key)

@app.post("/completion")
def responsegetter(messages):
    res=completion(model="groq/llama-3.1-8b-instant",messages=[{"role":"system","content":"you are an ai assistant be polite"},{"role":"user","content":messages}],api_key=api_key)
    print(res)
    return(res)


if __name__=="__main__":
    uvicorn.run("main:app",host="127.0.0.1",port=8000, reload= True)