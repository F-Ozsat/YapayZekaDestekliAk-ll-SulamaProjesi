import requests
from collections import defaultdict
from datetime import datetime
import joblib
import os

def bugunku_hava_verileri(sehir):
    api_key = "aef0e749a5326826e687cdc1f94dfc51"
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={sehir}&appid={api_key}&units=metric&lang=tr"
    
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Hata: {response.status_code}")
        return None

    data = response.json()
    bugun = datetime.now().strftime('%Y-%m-%d')
    bugun_ozet = {"yagis": 0.0, "nem": [], "sicaklik": [], "ruzgar": []}
    veri_bulundu = False

    for tahmin in data['list']:
        tarih = tahmin['dt_txt'].split(" ")[0]
        
        if tarih == bugun:
            veri_bulundu = True
            # Yağış verisini al ve kümülatif topla (mm cinsinden)
            yagis_3s = tahmin.get('rain', {}).get('3h', 0)
            bugun_ozet["yagis"] += yagis_3s
            
            bugun_ozet["nem"].append(tahmin['main']['humidity'])
            bugun_ozet["sicaklik"].append(tahmin['main']['temp'])
            bugun_ozet["ruzgar"].append(tahmin['wind']['speed'])

    if veri_bulundu:
        ort_sicaklik = sum(bugun_ozet['sicaklik']) / len(bugun_ozet['sicaklik'])
        ort_nem = sum(bugun_ozet['nem']) / len(bugun_ozet['nem'])
        max_ruzgar = max(bugun_ozet['ruzgar'])
        toplam_yagis = bugun_ozet['yagis']
        
        # Model girdisi (3 parametre) ve yağış verisini ayrı bir sözlük/tuple olarak dönüyoruz
        model_girdisi = [[ort_sicaklik, ort_nem, max_ruzgar]]
        return model_girdisi, toplam_yagis
    else:
        print("Bugün için henüz tahmin verisi bulunamadı.")
        return None, 0
    



#print(bugunku_hava_verileri("Kirklareli"))