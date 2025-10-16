
from __future__ import annotations

from typing import List, Optional

from sqlalchemy import ForeignKey
from Lovasapp.app.models import szemely
from app.extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import String, Integer

class Lakcim(db.Model):
    
    __tablename__ = "lakcimek"
    
    lakcim_id: Mapped[int] = mapped_column(primary_key=True)
    lakcim_varos: Mapped[str] = mapped_column(String(30))
    lakcim_utca: Mapped[str] = mapped_column(String(30))
    lakcim_iranyitoszam: Mapped[int]=mapped_column(Integer)
    
    
    szemely: Mapped["Szemely"]=relationship(back_populates="lakcim")
