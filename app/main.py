
from fastapi import FastAPI

from app.api.routes.reasearch_route import router
from app.api.routes.report_route import router as report_router
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(
    title="Multi-Agent Research System"
)



app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://multi-agent-research-and-report-sys.vercel.app"
       
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    router,
    prefix="/api"
)

app.include_router(
    report_router,
    prefix="/api"
    )

