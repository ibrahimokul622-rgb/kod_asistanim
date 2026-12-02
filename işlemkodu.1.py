kul_cevap = input("Devam edilsinmi? :").lower()
cevap = kul_cevap.lower()

if cevap == "evet":
    print("İşleme devam ediliyor...")
elif cevap == "yes":    
    print("İşleme devam ediliyor...")
else:
    print("İşlem durduruldu.")
