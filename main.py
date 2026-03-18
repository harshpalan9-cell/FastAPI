from fastapi import FastAPI
from routers import students, auth_router

from middleware.logging import log_request_time

app = FastAPI()
 
app.include_router(students.router)
app.middleware("http")(log_request_time)

app.include_router(auth_router.router)