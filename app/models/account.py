from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database import Base

class Account(Base):
    __tablename__ = "accounts"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    account_number = Column(
        String,
        unique=True,
        nullable=False
    )

    agency = Column(
        String,
        nullable=False
    )

    balance = Column(
        Numeric(15, 2),
        default=0
    )

    status = Column(
        String,
        default="ACTIVE"
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    user = relationship(
        "User"
    )