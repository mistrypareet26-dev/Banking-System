from fastapi import FastAPI
from api.routes import router
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from bank.exceptions import (
    AccountNotFoundError,
    InsufficientFundsError,
    InvalidAmountError
)


app = FastAPI(title = "Banking System API")

app.include_router(router)


@app.exception_handler(AccountNotFoundError)
async def account_not_found_handler(request: Request, exc: AccountNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)}
    )


@app.exception_handler(InsufficientFundsError)
async def insufficient_funds_handler(request: Request, exc: InsufficientFundsError):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)}
    )


@app.exception_handler(InvalidAmountError)
async def invalid_amount_handler(request: Request, exc: InvalidAmountError):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)}
    )