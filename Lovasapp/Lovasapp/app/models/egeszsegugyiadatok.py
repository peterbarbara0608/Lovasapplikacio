from datetime import date
from app.extensions import db, Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import String, Integer, Date
from sqlalchemy import ForeignKey, Column, Table
from typing import List, Optional
from werkzeug.security import generate_password_hash, check_password_hash




class Egeszsegugyiadat(db.Model):
    __tablename__="egeszsegugyi_adatok"
    
    vizsgalat_id: Mapped[int]=mapped_column(primary_key=True)
    vizsgalat_lo_id:Mapped[int]=mapped_column(ForeignKey("lovak.lo_id"))
    vizsgalat_lo:Mapped["Lo"]=relationship(back_populates="lo_vizsgalatok")
    
    vizsgalat_datum:Mapped[date]=mapped_column(Date)
    vizsgalat_tipus:Mapped[str]=mapped_column(String(30))
    vizsgalat_allatorvos:Mapped[str]=mapped_column(String(50))
    vizsgalat_tunetek:Mapped[str]=mapped_column(String(100))
    vizsgalat_diagnozis:Mapped[str]=mapped_column(String(60))
    vizsgalat_sulyossag:Mapped[str]=mapped_column(String(15))
    vizsgalat_kezeles:Mapped[str]=mapped_column(String(100))
    vizsgalat_gyogyszerek:Mapped[str]=mapped_column(String(100))
    vizsgalat_kimenetel:Mapped[str]=mapped_column(String(50))
    vizsgalat_oltas:Mapped[str]=mapped_column(String(50))
    vizsgalat_koltseg:Mapped[int]=mapped_column(Integer)





    
