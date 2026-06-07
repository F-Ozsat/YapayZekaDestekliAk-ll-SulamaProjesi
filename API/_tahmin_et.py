import requests
from collections import defaultdict
from datetime import datetime
import joblib
import os
import requests
from collections import defaultdict
from datetime import datetime
import _api_veri_cekme



# Mevcut dosyanın bulunduğu dizin
base_dir = os.path.dirname(os.path.abspath(__file__))
# Eğer pkl dosyaları script ile aynı klasördeyse:
model_path = os.path.join(base_dir, "su_ihtiyaci_tahmin.pkl")
poly_path = os.path.join(base_dir, "poly_features.pkl")



# 2. MODELLERİ YÜKLE
try:
    yuklenen_model = joblib.load(model_path)
    poly_donusturucu = joblib.load(poly_path)
    #print("Sistem: Model ve Dönüştürücü başarıyla yüklendi.")
except FileNotFoundError as e:
    #print(f"Hata: Dosya bulunamadı! Lütfen .pkl dosyalarının ana klasörde olduğundan emin ol.\nEksik dosya: {e}")
    exit() # Dosyalar yoksa devam etme


ham_veri = (_api_veri_cekme.bugunku_hava_verileri("Kirklareli"))[0]
yagis = (_api_veri_cekme.bugunku_hava_verileri("Kirklareli"))[1]

def tahmin_et():
# KRİTİK ADIM: 3 veriyi modelin beklediği 10 veriye dönüştürüyoruz
# (Daha önce konuştuğumuz LinearRegression 10 özellik bekliyor hatasını bu satır çözer)
    hazir_veri = poly_donusturucu.transform(ham_veri)

# Tahmin işlemini gerçekleştir
    tahmin = yuklenen_model.predict(hazir_veri)
    #print(f"Girdi Verileri: {ham_veri}")
    #print(f"Tahmin Edilen ET0 (Su İhtiyacı): {tahmin[0]:.4f}")
    return float(tahmin[0])







#tahmin_sonuc = round(tahmin_et(),2)
#yagis = round(yagis,2)


#print("--------------------------------------------------\n",ham_veri, "\n--------------------------------------------------")

#print(f"Net su ihtiyaci:{tahmin_sonuc-yagis} \nTahmin:{tahmin_sonuc} \nYagis:{yagis}","\n--------------------------------------------------\n")

