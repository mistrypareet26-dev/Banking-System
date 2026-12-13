from fastapi import APIRouter
from .schemas import AccountCreate, AccountResponse, TransactionRequest , TransactionResponse, CreateAccountResponse ,GetAccountRequest
from bank.accounts import Account
from bank.transaction import Transaction


router = APIRouter()

@router.get("/test")
def test_api():
    return {"message" : "API is working"}


@router.post("/accounts", response_model = CreateAccountResponse)
def create_account(request : AccountCreate):
    
    account_number = Account.create_account(
        request.holder_name,
        request.account_type
    ) 
    
    return {"account_number" : account_number}


@router.get("/accounts/{account_number}", response_model = AccountResponse)
def get_account(request : GetAccountRequest):
    
    account = Account.get_account(request.account_number)
    
    return account.to_dict()


    
    


    
    
    
    
    