from fastapi import FastAPI
from auth import router as auth_router
from books import router as books_router
from websocket_routes import router as websocket_router
app = FastAPI(title="Library Management API")

app.include_router(auth_router)
app.include_router(books_router)
app.include_router(websocket_router)

for route in app.routes:
    print(type(route).__name__, getattr(route, "path", None))