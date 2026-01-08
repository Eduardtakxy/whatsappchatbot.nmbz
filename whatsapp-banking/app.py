from fastapi import FastAPI
from pydantic import BaseModel

# Import routers
from routers import account, transfer, auth, selfie

app = FastAPI(title="WhatsApp Banking API", version="0.1.0")

# Include API routers
app.include_router(account.router)
app.include_router(transfer.router)
app.include_router(auth.router)
app.include_router(selfie.router)


class HealthResponse(BaseModel):
    status: str


@app.get("/", response_model=HealthResponse)
async def root():
    return {"status": "ok"}


@app.get("/version")
def get_version():
    return {"version": app.version}


class EchoRequest(BaseModel):
    message: str


@app.post("/echo")
async def echo(req: EchoRequest):
    return {"echo": req.message}
