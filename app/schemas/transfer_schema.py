from pydantic import BaseModel

class TransferRequest(BaseModel):
    to_account_number: str
    amount: float