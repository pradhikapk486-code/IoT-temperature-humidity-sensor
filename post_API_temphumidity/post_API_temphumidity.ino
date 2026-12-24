#include <WiFi.h>
#include <HTTPClient.h>
#include <DHT.h>
#include <time.h>

const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";
const char* serverName = "http://192.168.1.74:5000/sensor";

#define DHTPIN 5
#define DHTTYPE DHT22
DHT dht(DHTPIN, DHTTYPE);

struct SensorData
{
  float temperature;
  float humidity;
  String timestamp;

};

SensorData buffer[10];
int bufferIndex=0;

void setup() {
  

  Serial.begin(115200);
  dht.begin();

  WiFi.begin(ssid, password);

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println();
  Serial.println("WiFi Connected!");


  configTime(19800, 0, "pool.ntp.org");


}

void loop() {

  float humidity = dht.readHumidity();
  float temperature = dht.readTemperature();
 

temperature -= 2.0;

// Still print to Serial Monitor
Serial.print("Temperature: ");
Serial.println(temperature);

Serial.print("Humidity: ");
Serial.println(humidity);

if (WiFi.status() == WL_CONNECTED) {


    struct tm timeinfo;

char timestamp[30];

if (getLocalTime(&timeinfo) == false) { // getLocalTime is predifined, &timeinfo passes by reference. If its false then failure 
    Serial.println("Failed to get time");
    return;
}
strftime(timestamp,
         sizeof(timestamp),
         "%Y-%m-%d %H:%M:%S",
         &timeinfo);

    Serial.print("Timestamp: ");
    Serial.println(timestamp);


buffer[bufferIndex].temperature = temperature;
buffer[bufferIndex].humidity = humidity;
buffer[bufferIndex].timestamp = String(timestamp);

bufferIndex++;

if (bufferIndex == 10)
{
    HTTPClient http;

    http.begin(serverName);
    http.addHeader("Content-Type", "application/json");

    Serial.println("Buffer Full!");

    String json = "{\"readings\":[";

    for(int i = 0; i < bufferIndex; i++)
    {
    json +=
    "{\"temperature\": " + String(buffer[i].temperature) +
    ", \"humidity\": " + String(buffer[i].humidity) +
    ", \"timestamp\":\"" + buffer[i].timestamp + "\"}";

    if (i < bufferIndex - 1)
    {
        json += ",";
    }
}

json += "]}";

Serial.println(json);

int responseCode = http.POST(json);

if(responseCode == 200 || responseCode == 201)
{
    Serial.println("Upload successful!");
    bufferIndex = 0;
}
else
{
    Serial.println("Upload failed!");
}

http.end();

  Serial.print(" Response: ");
  Serial.println(responseCode);
  http.end();

   
    bufferIndex = 0;
}


    Serial.println("Stored in RAM");
    Serial.print("Buffer Size: ");
    Serial.println(bufferIndex);

    
}

delay(15000);
  // put your main code here, to run repeatedly:

}
