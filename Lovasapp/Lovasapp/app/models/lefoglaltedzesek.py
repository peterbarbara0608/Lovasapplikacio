from datetime import date
from app.extensions import db, Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import String, Integer, Date, DateTime
from sqlalchemy import ForeignKey, Column, Table
from typing import List, Optional
from werkzeug.security import generate_password_hash, check_password_hash



class LefoglaltEdzes(db.Model):
    __tablename__ = "lefoglalt_edzesek"
    foglalas_id: Mapped[int] = mapped_column(Integer, primary_key=True)

    foglalas_edzes_id: Mapped[int] = mapped_column(ForeignKey("edzesek.edzes_id"))
    foglalas_edzes:Mapped["Edzes"]=relationship(back_populates="foglalasok")
    
    foglalas_lovas_id: Mapped[int] = mapped_column(ForeignKey("lovasok.lovas_id"))
    foglalas_lovas:Mapped["Lovas"]=relationship(back_populates="foglalasok")

    foglalas_lo_id: Mapped[int] = mapped_column(ForeignKey("lovak.lo_id"))
    foglalas_lo: Mapped["Lo"]=relationship(back_populates="foglalasok")

   
