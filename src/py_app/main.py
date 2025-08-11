from fastapi import FastAPI

from py_app.routers import items

app = FastAPI()

routers = [items.router]

for router in routers:
    app.include_router(router)
