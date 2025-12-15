from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import time
import routes_main
app = FastAPI()

origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    # session_id = request.cookies.get('session_id')
    return response

app.include_router(routes_main.router, prefix="/api", tags=["Device"])
