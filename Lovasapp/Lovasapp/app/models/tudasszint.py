from datetime import date
from app.extensions import db, Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import String, Integer, Date
from sqlalchemy import ForeignKey, Column, Table
from typing import List, Optional
from werkzeug.security import generate_password_hash, check_password_hash




class Tudasszint(db.Model):
    __tablename__ = "tudasszint"

    tudasszint_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    megnevezes:    Mapped[str] = mapped_column(String(80))

    lovasok: Mapped[List["Lovas"]] = relationship(back_populates="lovas_tudasszint")
