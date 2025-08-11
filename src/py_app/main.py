from fastapi import FastAPI

from py_app.errors import CustomError, custom_error_handler
from py_app.routers import items

app = FastAPI()

routers = [items.router]
for router in routers:
    app.include_router(router)

app.add_exception_handler(CustomError, custom_error_handler)
