from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import production, anomalias, retardos
from routers import pieces

import logging
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(production.router)
app.include_router(pieces.router)
app.include_router(anomalias.router)
app.include_router(retardos.router)
logging.basicConfig(level=logging.DEBUG)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)