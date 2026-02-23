# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from app.routes import lead_routes

# app = FastAPI(title="AfricaSights Travel Assistant API")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # Change in production
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# app.include_router(lead_routes.router)

# @app.get("/")
# async def health_check():
#     return {"message": "AfricaSights API running 🚀"}


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.routes import lead_routes
import os

app = FastAPI(title="AfricaSights Travel Assistant API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(lead_routes.router)

# Path to React build
FRONTEND_BUILD_DIR = "frontend_build"

# Serve static assets (JS, CSS)
app.mount(
    "/static",
    StaticFiles(directory=os.path.join(FRONTEND_BUILD_DIR, "static")),
    name="static",
)

# Serve React app
@app.get("/{full_path:path}")
async def serve_react_app(full_path: str):
    file_path = os.path.join(FRONTEND_BUILD_DIR, full_path)

    if os.path.exists(file_path) and os.path.isfile(file_path):
        return FileResponse(file_path)

    return FileResponse(os.path.join(FRONTEND_BUILD_DIR, "index.html"))