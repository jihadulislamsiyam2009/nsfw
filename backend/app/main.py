from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import auth, projects, files, execution, ai, websocket, marketplace, database
from app.middleware.security import SecurityMiddleware
import os

app = FastAPI(title="Enterprise Web IDE API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(SecurityMiddleware)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(projects.router, prefix="/api/projects", tags=["projects"])
app.include_router(files.router, prefix="/api/files", tags=["files"])
app.include_router(execution.router, prefix="/api/execution", tags=["execution"])
app.include_router(ai.router, prefix="/api/ai", tags=["ai"])
app.include_router(marketplace.router, prefix="/api/marketplace", tags=["marketplace"])
app.include_router(database.router, prefix="/api/database", tags=["database"])

app.mount("/ws", websocket.socket_app)

@app.get("/")
async def root():
    return {"message": "Welcome to the Enterprise Web IDE API"}

import redis
from sqlalchemy.sql import text
from app.core.database import engine

@app.get("/health")
async def health_check():
    health_status = {"status": "healthy", "components": {}}
    
    # Check Database
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        health_status["components"]["database"] = "up"
    except Exception as e:
        health_status["status"] = "degraded"
        health_status["components"]["database"] = f"down: {str(e)}"
    
    # Check Redis
    try:
        r = redis.from_url(os.getenv("REDIS_URL", "redis://redis:6379/0"))
        r.ping()
        health_status["components"]["redis"] = "up"
    except Exception as e:
        health_status["status"] = "degraded"
        health_status["components"]["redis"] = f"down: {str(e)}"
        
    return health_status
