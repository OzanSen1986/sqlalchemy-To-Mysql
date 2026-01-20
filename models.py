from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, DeclarativeBase,mapped_column, relationship
from typing import Optional
from datetime import datetime, timezone

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    first_name: Mapped[str] = mapped_column(String(60), nullable=False)
    last_name: Mapped[str] = mapped_column(String(60), nullable=False)
    gender: Mapped[str] = mapped_column(String(10), nullable=False)
    disability: Mapped[bool] = mapped_column()
    years_of_experience: Mapped[int] = mapped_column(Integer, nullable=True)
    salary: Mapped[float] = mapped_column()
    identity_no: Mapped[str] = mapped_column(String(11), nullable=False, unique=True)
    country: Mapped[str] = mapped_column(String(50), nullable=True, default="USA")
    state: Mapped[str] = mapped_column(String(50), nullable=True, default="Texas")
    postCode: Mapped[int] = mapped_column(Integer, nullable=False, default=99999)
    join_date: Mapped[datetime] = mapped_column(default=datetime.now(timezone.utc))

    addresses: Mapped[list["Address"]] = relationship(back_populates='user', cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"User(id={self.id!r}, first_name={self.first_name!r}, last_name={self.last_name!r})"

class Address(Base):
    __tablename__ = 'address'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email_address: Mapped[str] = mapped_column(String(40), nullable=False, unique=True)
    is_secured: Mapped[bool] = mapped_column(nullable=False)
    api_key: Mapped[str] = mapped_column(String(50), nullable=True, default=None)
    hostname: Mapped[str] = mapped_column(String(50), nullable=False, default="localhost")
    port: Mapped[int] = mapped_column(Integer, nullable=False, default=3306)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    active_user: Mapped[bool] = mapped_column(nullable=False)
    acceptance_date: Mapped[datetime] = mapped_column(default=datetime.now(timezone.utc))

    user: Mapped[User]= relationship(back_populates= 'addresses')

    def __repr__(self) -> str:
        return f"Address(id={self.id!r}, email_address={self.email_address!r})"


