from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, DeclarativeBase,mapped_column, relationship
from typing import Optional


class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = 'user_account'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(60), nullable=False)
    fullname: Mapped[Optional[str]] = mapped_column(String(60), nullable=True)

    addresses: Mapped[list["Address"]] = relationship(back_populates='user', cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"User(id={self.id!r}, name={self.name!r}, fullname={self.fullname!r})"


class Address(Base):
    __tablename__ = 'address'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email_address: Mapped[str] = mapped_column(String(40), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("user_account.id"))

    user: Mapped[User]= relationship(back_populates= 'addresses')

    def __repr__(self) -> str:
        return f"Address(id={self.id!r}, email_address={self.email_address!r})"


