from datetime import date
from app.extensions import db, Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import String, Integer, Date
from sqlalchemy import ForeignKey, Column, Table
from typing import List, Optional
from werkzeug.security import generate_password_hash, check_password_hash



class Lovas(db.Model):
    __tablename__ = "lovasok"

    lovas_szemely_id: Mapped[int] = mapped_column(ForeignKey("szemelyek.szemely_id"), primary_key=True)
    lovas_szemely: Mapped["Szemely"]=relationship(back_populates="lovas_profil")
    lovas_tudasszint_id: Mapped[int] = mapped_column(ForeignKey("tudasszint.tudasszint_id"))
    lovas_tudasszint: Mapped["Tudasszint"] = relationship(back_populates="lovasok")
    
    foglalasok: Mapped[List["LefoglaltEdzes"]] = relationship(back_populates="foglalas_lovas")
