from fastapi import FastAPI

from app.routes import analytics, users

app = FastAPI(
    title="AI SaaS Analytics API",
    description="A production-style SQL learning project using PostgreSQL, FastAPI, SQLAlchemy, Alembic, and Docker.",
    version="1.0.0",
)

app.include_router(users.router)
app.include_router(analytics.router)


@app.get("/")
def root():
    return {
        "message": "AI SaaS Analytics API is running",
        "docs": "/docs",
    }