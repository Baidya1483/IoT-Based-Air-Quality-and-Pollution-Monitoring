#include <WiFi.h>
#include "DHT.h"

// Hardware Pin Framework Configurations
#define DHTPIN 4
#define DHTTYPE DHT22
#define MQ135_PIN 34
#define BUZZER_PIN 25
#define LED_RED 26
#define LED_GREEN 27

// Network Infrastructure Identity Configuration
const char* WIFI_SSID = "YOUR_WIFI_SSID";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";

// ThingSpeak Channel API Framework
const char* THINGSPEAK_SERVER = "api.thingspeak.com";
String WRITE_API_KEY = "YOUR_THINGSPEAK_WRITE_KEY"; 

DHT dht(DHTPIN, DHTTYPE);
WiFiClient netClient;

void setup() {
    Serial.begin(115200);
    
    // Initialize Hardware Interface Channels
    pinMode(MQ135_PIN, INPUT);
    pinMode(BUZZER_PIN, OUTPUT);
    pinMode(LED_RED, OUTPUT);
    pinMode(LED_GREEN, OUTPUT);
    
    // Ensure default safe status states
    digitalWrite(BUZZER_PIN, LOW);
    digitalWrite(LED_RED, LOW);
    digitalWrite(LED_GREEN, HIGH);
    
    dht.begin();
    initiateWiFiConnection();
}

void initiateWiFiConnection() {
    Serial.print("Connecting to Network SSID: ");
    Serial.println(WIFI_SSID);
    WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
    
    while (WiFi.status() != WL_CONNECTED) {
        delay(500);
        Serial.print(".");
    }
    Serial.println("\nNetwork link successfully established!");
    Serial.print("IP Address allocated: ");
    Serial.println(WiFi.localIP());
}

void loop() {
    // Reconnect to network if dropped
    if (WiFi.status() != WL_CONNECTED) {
        initiateWiFiConnection();
    }

    // Sample telemetry feeds from hardware sensors
    float temperature = dht.readTemperature();
    float humidity = dht.readHumidity();
    int rawGasMetric = analogRead(MQ135_PIN);
    
    // Handle sensor read failure conditions
    if (isnan(temperature) || isnan(humidity)) {
        Serial.println("Warning: Critical breakdown reading from DHT sensor matrix.");
        return;
    }

    // Simple mapping strategy for demo environments to compute an arbitrary evaluation Index
    // In real applications, this maps mathematically directly into PPM levels
    float syntheticAQI = (rawGasMetric / 4095.0) * 500.0;
    
    String pollutionCategory = "";
    bool triggeringAlert = false;

    // Classification Decision Tree System
    if (syntheticAQI <= 50.0) {
        pollutionCategory = "Good";
        digitalWrite(LED_GREEN, HIGH);
        digitalWrite(LED_RED, LOW);
        digitalWrite(BUZZER_PIN, LOW);
    } else if (syntheticAQI <= 100.0) {
        pollutionCategory = "Moderate";
        digitalWrite(LED_GREEN, HIGH);
        digitalWrite(LED_RED, HIGH); // Combined structural color mix
        digitalWrite(BUZZER_PIN, LOW);
    } else if (syntheticAQI <= 200.0) {
        pollutionCategory = "Poor";
        digitalWrite(LED_GREEN, LOW);
        digitalWrite(LED_RED, HIGH);
        digitalWrite(BUZZER_PIN, LOW);
    } else {
        pollutionCategory = "Hazardous";
        digitalWrite(LED_GREEN, LOW);
        digitalWrite(LED_RED, HIGH);
        triggeringAlert = true;
    }

    // Execute physical acoustic notification routines if threshold is violated
    if (triggeringAlert) {
        digitalWrite(BUZZER_PIN, HIGH);
        delay(200);
        digitalWrite(BUZZER_PIN, LOW);
    }

    // Output runtime data directly to serial bus console
    Serial.println("=========================================");
    Serial.printf("Metrics Captured: Temp: %.2f°C | Humid: %.2f%%\n", temperature, humidity);
    Serial.printf("Gas Evaluation Value (Raw): %d | Derived AQI Metric: %.1f\n", rawGasMetric, syntheticAQI);
    Serial.println("Current Assessment Category: " + pollutionCategory);

    // Send payload data directly to the cloud dashboard endpoint
    transmitTelemetryToCloud(syntheticAQI, temperature, humidity, rawGasMetric);
    
    // Enforce 15-second update intervals required by the free-tier ThingSpeak API
    delay(15000); 
}

void transmitTelemetryToCloud(float aqi, float temp, float humid, int rawGas) {
    if (netClient.connect(THINGSPEAK_SERVER, 80)) {
        String postPayload = "api_key=" + WRITE_API_KEY +
                             "&field1=" + String(aqi) +
                             "&field2=" + String(temp) +
                             "&field3=" + String(humid) +
                             "&field4=" + String(rawGas);
                             
        netClient.println("POST /update HTTP/1.1");
        netClient.println("Host: api_keys.thingspeak.com");
        netClient.println("Connection: close");
        netClient.println("Content-Type: application/x-www-form-urlencoded");
        netClient.print("Content-Length: ");
        netClient.println(postPayload.length());
        netClient.println();
        netClient.print(postPayload);
        
        Serial.println("Telemetry successfully pushed to cloud metrics dashboard database.");
    } else {
        Serial.println("Error connecting to cloud analytics servers.");
    }
    netClient.stop();
}