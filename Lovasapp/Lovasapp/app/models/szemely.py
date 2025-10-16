
from datetime import date
from app.extensions import db, Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import String, Integer, Date
from sqlalchemy import ForeignKey, Column, Table, UniqueConstraint, CheckConstraint
from typing import List, Optional
from werkzeug.security import generate_password_hash, check_password_hash



SzemelyJogosultsag=Table(
    "szemely_jogosultsag",
    db.metadata,
    Column("szemely_id", db.ForeignKey("szemelyek.szemely_id")),
    Column("jogosultsag_id",db.ForeignKey("jogosultsagok.jogosultsag_id"))
    )


SzuloGyerek = Table(
    "szulo_gyerek",
    Base.metadata,
    Column("szulo_id",  ForeignKey("szemelyek.szemely_id"), primary_key=True),
    Column("gyerek_id", ForeignKey("szemelyek.szemely_id"), primary_key=True),
    UniqueConstraint("szulo_id", "gyerek_id", name="uq_szulo_gyerek"),
    CheckConstraint("szulo_id <> gyerek_id", name="ck_szulo_gyerek_not_self")
)




class Szemely(db.Model):
    
    __tablename__="szemelyek"
    
    szemely_id: Mapped[int] = mapped_column(primary_key=True)
    szemely_nev: Mapped[str]=mapped_column(String(40))
    szemely_szuletesidatum:Mapped[date]=mapped_column(Date)
    szemely_telefonszam: Mapped[str]= mapped_column(String(12))
    szemely_emailcim: Mapped[str]=mapped_column(String(40))
    
    szemely_lakcimid:Mapped[int]=mapped_column(ForeignKey("lakcimek.lakcim_id"))
    szemely_lakcim:Mapped["Lakcim"]=relationship(back_populates="szemelyek")
    
    jogosultsagok:Mapped[List["Jogosultsag"]]=relationship(secondary=SzemelyJogosultsag, back_populates="szemelyek")
    

    gyerekei: Mapped[List["Szemely"]] = relationship(
        "Szemely",
        secondary=SzuloGyerek,
        primaryjoin=szemely_id == SzuloGyerek.c.szulo_id,
        secondaryjoin=szemely_id == SzuloGyerek.c.gyerek_id,
        backref="szulei",
        lazy="selectin",
    )


