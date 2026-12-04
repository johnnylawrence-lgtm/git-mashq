from sqlmodel import Session
from asaxiy.database import make_engine
from asaxiy.crud import mahsulot_yaratish, mahsulot_yangilash, mahsulot_ochirish, mahsulotlar_royxati, mahsulot_olish
from asaxiy.schemas import MahsulotKirish, MahsulotYangilash

engine = make_engine()

with Session(engine) as session:
    mahsulot = mahsulot_yaratish(
        session,
        MahsulotKirish(
            kategoriya_id=2,
            nomi='Rangli qalam',
            narxi=18000,
            ombor_qoldigi=10
        )
    )

    print('CREATE (mahsulot id):', mahsulot.id)
    print('Mahsulot nomi:', mahsulot.nomi)

    yangisi = mahsulot_yangilash(
        session, mahsulot.id, MahsulotYangilash(narxi=20000)
    )

    print('UPDATE:', yangisi.narxi)

with Session(engine) as engine:
    mahsulot = mahsulot_yaratish(
        session,
        MahsulotKirish(
            kategoriya_id=1,
            nomi='test uchun daftar',
            narxi=2000,
            ombor_qoldigi=8
        )
    )

    print('CREATE:', mahsulot.id)
    print('Mahsulot nomi:', mahsulot.nomi)

    mahsulot_ochirish(session, mahsulot.id)

    print('DELETE:', len(mahsulotlar_royxati(session, 1)))
