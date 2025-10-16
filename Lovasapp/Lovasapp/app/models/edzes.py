from datetime import date
from app.extensions import db, Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import String, Integer, Date
from sqlalchemy import ForeignKey, Column, Table
from typing import List, Optional
from werkzeug.security import generate_password_hash, check_password_hash



class Edzes(db.Model):
    __tablename__ = "edzesek"
    
    edzes_id: Mapped[int]=mapped_column(primary_key=True)
    edzes_datum: Mapped[date]=mapped_column(Date)
    edzes_idopont: Mapped[date]=mapped_column(Date)
    edzes_ar: Mapped[int]=mapped_column(Integer)
    
    edzes_edzo_id: Mapped[int] = mapped_column(ForeignKey("szemelyek.szemelyek_id"))
    edzes_edzo: Mapped["Szemely"] = relationship(back_populates="edzesei_edzokent")
    

    edzes_lo_id:Mapped[Optional[int]] = mapped_column(ForeignKey("lovak.lo_id"))
    edzes_lo:Mapped[Optional["Lo"]] = relationship(back_populates="edzesei")
    

    foglalasok: Mapped[List["LefoglaltEdzes"]] = relationship(back_populates="edzes")


    
