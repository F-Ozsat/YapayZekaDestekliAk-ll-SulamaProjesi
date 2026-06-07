#include <WiFi.h>
#include <HTTPClient.h>
#include <ArduinoJson.h>

// --- WiFi Bilgileri ---
const char* ssid = "Wifi Name";
const char* password = "Şifre";
const char* serverName = "Sunucu Adresi";

// --- Donanım Pinleri ---
const int motorPin1 = 25; 
const int motorPin2 = 26; 
const int enablePin = 27; 

// --- Kalibrasyon ---
// image.png'deki R385 motoru için: 1 Litre = 33333 milisaniye çalışma
const unsigned long LITRE_TO_MS = 33333; 

unsigned long sonVeriZamani = 0;
const unsigned long veriGondermeAraligi = 10000; // API'yi 1 dakikada bir kontrol et

void setup() {
  Serial.begin(115200);
  
  pinMode(motorPin1, OUTPUT);
  pinMode(motorPin2, OUTPUT);
  pinMode(enablePin, OUTPUT);
  
  digitalWrite(motorPin1, LOW);
  digitalWrite(motorPin2, LOW);

  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi Bağlandı!");
}

void loop() {
  unsigned long suan = millis();

  // --- API'DEN VERİ ÇEKME ---
  if (suan - sonVeriZamani >= veriGondermeAraligi) {
    if (WiFi.status() == WL_CONNECTED) {
      HTTPClient http;
      http.begin(serverName);
      
      int httpResponseCode = http.GET(); 

      if (httpResponseCode > 0) {
        String response = http.getString();
        float hedefLitre = response.toFloat(); 
        
        if (hedefLitre > 0) {
          Serial.print("Sulama Başlıyor! Hedef: "); 
          Serial.print(hedefLitre); Serial.println(" Litre");

          // SULAMA İŞLEMİ (TEK SEFERDE)
          unsigned long calismaSuresiMs = hedefLitre * LITRE_TO_MS;

          digitalWrite(motorPin1, HIGH);
          digitalWrite(motorPin2, LOW);
          analogWrite(enablePin, 255); // Tam güç

          delay(calismaSuresiMs); // Tüm su bitene kadar bekle

          digitalWrite(motorPin1, LOW);
          digitalWrite(motorPin2, LOW);
          analogWrite(enablePin, 0);

          Serial.println("Sulama Tamamlandı.");
        }
      } else {
        Serial.println("API Hatası: " + String(httpResponseCode));
      }
      http.end();
    }
    sonVeriZamani = millis(); // Bir sonraki kontrol için zamanı güncelle
  }
}