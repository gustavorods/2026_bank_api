from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.routes.user_route import router as user_router

from app.routes.auth_route import (
    router as auth_router
    )

from app.routes.account_route import (
    router as account_router
)

from app.routes.transfer_route import router as transfer_router

from app.routes.statement_route import router as statement_router


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user_router)
app.include_router(auth_router)
app.include_router(account_router)
app.include_router(transfer_router)
app.include_router(statement_router)