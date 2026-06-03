from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    DateTime,
    ForeignKey
)

from datetime import datetime

from app.database import Base

from sqlalchemy import Enum
import enum


class TransactionType(str, enum.Enum):
    TRANSFER_IN = "TRANSFER_IN"
    TRANSFER_OUT = "TRANSFER_OUT"

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True)

    from_account_id = Column(Integer, ForeignKey("accounts.id"))
    to_account_id = Column(Integer, ForeignKey("accounts.id"))

    amount = Column(Numeric(15, 2), nullable=False)

    status = Column(
        String,
        default="SUCCESS"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    transaction_type = Column(
        Enum(TransactionType),
        nullable=False
    )