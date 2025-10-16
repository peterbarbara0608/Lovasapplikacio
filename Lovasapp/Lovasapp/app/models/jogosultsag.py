
from __future__ import annotations

from typing import List, Optional

from sqlalchemy import ForeignKey
from Lovasapp.app.models import szemely
from app.extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import String, Integer




class Jogosultsag(db.Model):
    __tablename__ = "jogosultsagok"

    jogosultsag_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    jogosultsag:    Mapped[str] = mapped_column(String(50), nullable=False, unique=True)

    szemelyek: Mapped[List["Szemely"]] = relationship(
        "Szemely",
        secondary=SzemelyJogosultsag,      
        back_populates="jogosultsagok",
        lazy="selectin",
    )
