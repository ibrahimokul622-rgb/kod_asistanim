INDIRIM_ORANI = 0.15
urun_fiyati = float(input("Ürün fiyatını giriniz: "))
print(type(urun_fiyati))

indirim_tutari = urun_fiyati * INDIRIM_ORANI
indirimli_urun_fiyati = urun_fiyati - indirim_tutari

print(f"İndirim tutarı: {indirim_tutari} TL")
print(f"İndirimli satış fiyatı: {indirimli_urun_fiyati} TL")
