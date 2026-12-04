from sqlmodel import Session, select

from .models import Mijoz, Mahsulot, Buyurtma, BuyurtmaQatori
from .schemas import BuyurtmaSorovi
from .service import buyurtma_ber
from .database import make_engine

engine = make_engine()

# Test uchun ma'lumotlar
with Session(engine) as session:
    # mijoz = Mijoz(ism="Michael", familiya='Johnson', telefon='+998910001234', manzil='Somewhere in the planet')

    # uy_vazifa_daftar = Mahsulot(
    #     kategoriya_id=1, nomi='Uy vazifa daftari', narxi=3_000, ombor_qoldigi=5
    # )

    # session.add_all([uy_vazifa_daftar])
    # session.commit()
    #
    # session.refresh(uy_vazifa_daftar)

    uy_vazifa_daftar_id = session.exec(
        select(Mahsulot.id).where(Mahsulot.nomi == 'Uy vazifa daftari')
    ).one()

    # uy_vazifa_daftar_id = uy_vazifa_daftar.id


    mijoz_id = session.exec(
        select(Mijoz.id).where(Mijoz.ism == 'Michael')
    ).one()

# Buyurtma 1 - urinish
# sorov = BuyurtmaSorovi(
#     mijoz_id=mijoz_id,
#     qatorlar=[
#         {"mahsulot_id": uy_vazifa_daftar_id, "soni": 3},
#     ],
# )

# Buyurtma 2-urinish, ombor qoldig'idan ko'p olishga urinish
# sorov = BuyurtmaSorovi(
#     mijoz_id=mijoz_id,
#     qatorlar=[
#         {"mahsulot_id": uy_vazifa_daftar_id, "soni": 4},
#     ],
# )

# Buyurtma 3-urinish, ombor qoldig'i yetarli miqdor
sorov = BuyurtmaSorovi(
    mijoz_id=mijoz_id,
    qatorlar=[
        {"mahsulot_id": uy_vazifa_daftar_id, "soni": 2},
    ],
)



buyurtma = buyurtma_ber(engine, sorov)

print("Buyurtma ID:", buyurtma.id)
print("Umumiy summa:", buyurtma.umumiy_summa)

engine.dispose()
