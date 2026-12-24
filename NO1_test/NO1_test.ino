#include <DHT.h>

#define DHTPIN 5          // OUT pin connected to GPIO4
#define DHTTYPE DHT22

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(115200);
  dht.begin();
}

void loop() {
  float humidity = dht.readHumidity();
  float temperature = dht.readTemperature();
  temperature = temperature-2.0;

  if (isnan(humidity) || isnan(temperature)) {
    Serial.println("Failed to read from DHT22!");
  } else {
    Serial.print("Temperature: ");
    Serial.print(temperature);
    Serial.print(" °C  Humidity: ");
    Serial.print(humidity);
    Serial.println(" %");
  }

  delay(2000);
}