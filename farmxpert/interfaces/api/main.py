from fastapi import FastAPI
from fastapi.responses import ORJSONResponse
from fastapi.middleware.cors import CORSMiddleware

from config.settings import settings
from interfaces.api.routes import health_routes, orchestrator_routes, agent_routes, farm_routes, auth_routes, agent_info_routes, super_agent
from interfaces.api.middleware.logging_middleware import RequestLoggingMiddleware


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name, default_response_class=ORJSONResponse)

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "http://localhost:3001",
            "http://127.0.0.1:3001"
        ],
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        allow_headers=["*"],
        expose_headers=["*"],
    )

    app.add_middleware(RequestLoggingMiddleware)
    app.include_router(health_routes.router, prefix="/api")
    app.include_router(auth_routes.router, prefix="/api")
    app.include_router(agent_info_routes.router, prefix="/api")
    app.include_router(orchestrator_routes.router, prefix="/api")
    app.include_router(agent_routes.router, prefix="/api")
    app.include_router(farm_routes.router, prefix="/api")
    app.include_router(super_agent.router, prefix="/api")

    return app


app = create_app()


