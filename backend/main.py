from fastapi import FastAPI
from configs.pydantic_settings import env
from routers.v1.AuthRouter import AuthRouter
from routers.v1.UserRouter import UserRouter
from utils.helpers import activate_logger_info


activate_logger_info()


app = FastAPI(
    title=env.APP_NAME,
    description=env.API_DESCRIPTION,
    version=env.API_VERSION,
    docs_url="/docs" if env.ENVIRONMENT == 'DEVELOPMENT' else None,
    redoc_url="/redoc" if env.ENVIRONMENT == 'DEVELOPMENT' else None,
    openapi_url="/docs/openapi.json" if env.ENVIRONMENT == 'DEVELOPMENT' else None,
    debug=env.DEBUG_MODE,
)

app.include_router(AuthRouter)
app.include_router(UserRouter)

