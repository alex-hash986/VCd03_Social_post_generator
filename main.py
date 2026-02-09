from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.services.agent_logic import SocialAgent

app = FastAPI(title="Social Post Generator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PostRequest(BaseModel):
    url: str
    style: str = "ироничный"

agent = SocialAgent()

@app.get("/")
def health_check():
    return {"status": "ok"}

@app.post("/generate")
async def generate_post(request: PostRequest):
    try:
        result = agent.generate_post(request.url, request.style)
        return {"post": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
