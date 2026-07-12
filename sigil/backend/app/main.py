from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import ingest, suggest, verify, sandbox, sign, deploy, inclusivity

app = FastAPI(title="Sigil API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ingest.router, prefix="/api/ingest", tags=["Ingest"])
app.include_router(suggest.router, prefix="/api/suggest", tags=["Suggest"])
app.include_router(verify.router, prefix="/api/verify", tags=["Verify"])
app.include_router(sandbox.router, prefix="/api/sandbox", tags=["Sandbox"])
app.include_router(sign.router, prefix="/api/sign", tags=["Sign"])
app.include_router(deploy.router, prefix="/api/deploy", tags=["Deploy"])
app.include_router(inclusivity.router, prefix="/api/inclusivity", tags=["Inclusivity"])

@app.get("/")
def read_root():
    return {"status": "Sigil API is running"}
