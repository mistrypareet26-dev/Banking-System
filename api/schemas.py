from pydantic import BaseModel, Field
from typing import Annotated, Literal


class AccountCreate(BaseModel):
    holder_name: str
    account_type: Literal["SAVINGS", "SALARY", "CURRENT"]

class CreateAccountResponse(BaseModel):
    account_number : str

class GetAccountRequest(BaseModel):
    account_number : str

class TransactionRequest(BaseModel):
    amount: Annotated[float, Field(gt=0)]


class AccountResponse(BaseModel):
    account_number: str
    holder_name: str
    account_type: str
    balance: Annotated[float, Field(ge=0)]


class TransactionResponse(BaseModel):
    account_number: str
    transaction_id: str
    transaction_type: Literal["DEPOSIT", "WITHDRAW"]
    amount: float
    transaction_time: str
    balance: Annotated[float, Field(ge=0)]