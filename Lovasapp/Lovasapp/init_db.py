from __future__ import annotations
from datetime import date, time, datetime

from app import create_app, db
from config import Config

app = create_app(config_class=Config)
app.app_context().push()


from app.models.edzes import Edzes
from app.models.egeszsegugyiadatok import Egeszsegugyiadat
from app.models.jogosultsag import Jogosultsag
from app.models.lakcim import Lakcim
from app.models.lefoglaltedzesek import LefoglaltEdzes
from app.models.Lo import Lo
from app.models.lovas import Lovas
from app.models.szemely import Szemely
from app.models.tudasszint import Tudasszint


roles = [
    Jogosultsag(jogosultsag="admin"),
    Jogosultsag(jogosultsag="szulo"),
    Jogosultsag(jogosultsag="lovas"),
    Jogosultsag(jogosultsag="edzo"),
    Jogosultsag(jogosultsag="allatorvos"),
]
db.session.add_all(roles)





levels = [
    Tudasszint(megnevezes="Kezdo"),
    Tudasszint(megnevezes="Kozephalado"),
    Tudasszint(megnevezes="Halado"),
]
db.session.add_all(levels)
db.session.flush() 







addr_parent = Lakcim(lakcim_varos="Veszprem", lakcim_utca="Egyetem u. 1.", lakcim_iranyitoszam="8200")
addr_child  = Lakcim(lakcim_varos="Veszprem", lakcim_utca="Minta koz 2.",  lakcim_iranyitoszam="8200")
addr_coach  = Lakcim(lakcim_varos="Papa",     lakcim_utca="Edzo u. 3.",    lakcim_iranyitoszam="8500")
db.session.add_all([addr_parent, addr_child, addr_coach])
db.session.flush()


parent = Szemely(
    szemely_nev="Teszt Aniko",
    szemely_emailcim="szulo@example.com",
    szemely_telefonszam="+36201234567",
    szemely_szuletesidatum=date(1985, 5, 10),
)
parent.lakcim = addr_parent


child = Szemely(
    szemely_nev="Teszt Lili",
    szemely_emailcim="lovas@example.com",
    szemely_telefonszam="+36205550000",
    szemely_szuletesidatum=date(2012, 3, 14),
)
child.lakcim = addr_child


coach = Szemely(
    szemely_nev="Kovacs Daniel",
    szemely_emailcim="edzo@example.com",
    szemely_telefonszam="+36207778888",
    szemely_szuletesidatum=date(1990, 9, 1),
)
coach.lakcim = addr_coach

db.session.add_all([parent, child, coach])
db.session.flush()



parent.gyerekei.append(child)




parent.jogosultsagok.append( next(r for r in roles if r.jogosultsag == "szulo") )
parent.jogosultsagok.append( next(r for r in roles if r.jogosultsag == "admin") )
child.jogosultsagok.append(  next(r for r in roles if r.jogosultsag == "lovas") )
coach.jogosultsagok.append(  next(r for r in roles if r.jogosultsag == "edzo") )




lovas = Lovas(
    lovas_id=child.szemely_id,  
    lovas_tudasszint=next(l for l in levels if l.megnevezes == "Kezdo")
)
db.session.add(lovas)






horse = Lo(
    lo_nev="Csillag",
    lo_szuletesi_datum=date(2015, 6, 1),
    tulaj=parent
)
db.session.add(horse)
db.session.flush()





health = EgeszsegugyiAdat(
    vizsgalat_lo_id=horse.lo_id,
    vizsgalat_datum=date.today(),
    vizsgalat_tipus="oltas",
    vizsgalat_allatorvos="Dr. Allatorvos Lajos",
    vizsgalat_oltas="Tetanusz",
)
db.session.add(health)






training = Edzes(
    edzes_datum=date.today(),
    edzes_idopont=time(16, 0),
    edzes_ar=8000,
    edzes_edzo=coach,   
    edzes_lo=None,      
)
db.session.add(training)
db.session.flush()

booking = LefoglaltEdzes(
    foglalas_edzes_id=training.edzes_id,
    foglalas_lovas_id=lovas.lovas_id,
    foglalas_lo_id=horse.lo_id
)
db.session.add(booking)

db.session.commit()


print("--- Seed kesz ---")
print("Szulo:", parent.szemely_nev, "| Gyerekei:", [g.szemely_nev for g in parent.gyerekei])
print("Gyerek szerepei:", [r.jogosultsag for r in child.jogosultsagok])
print("Lovas szint:", lovas.lovas_tudasszint.megnevezes if lovas.lovas_tudasszint else None)
print("Lo:", horse.lo_nev, "| Tulaj:", horse.tulaj.szemely_nev if horse.tulaj else None)
print("Edzes:", training.edzes_datum, training.edzes_idopont, "| Edzo:", training.edzes_edzo.szemely_nev)
print("Foglalas:", booking.foglalas_id, "| Lovas ID:", booking.foglalas_lovas_id, "| Statusz:", booking.statusz)
