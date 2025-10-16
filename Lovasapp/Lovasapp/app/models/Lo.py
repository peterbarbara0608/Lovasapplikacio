
from datetime import date
from app.extensions import db, Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import String, Integer, Date
from sqlalchemy import ForeignKey, Column, Table
from typing import List, Optional
from werkzeug.security import generate_password_hash, check_password_hash




class Lo(db.Model):
    __tablename__ = "lovak"
    lo_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    lo_nev: Mapped[str] = mapped_column(String(120))
    lo_szuletesi_datum: Mapped[date] = mapped_column(Date)
    
    lo_tulaj_id: Mapped[int] = mapped_column(ForeignKey("szemelyek.szemely_id"))
    lo_tulaj: Mapped["Szemely"] = relationship(back_populates="lovak")
    

    lo_vizsgalatok: Mapped[List["EgeszsegugyiAdat"]] = relationship(back_populates="vizsgalat_lo")
    

    foglalasok: Mapped[List["LefoglaltEdzes"]] = relationship(back_populates="foglalas_lo")


  