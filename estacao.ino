/*
  Estação de Monitoramento Ambiental
  Lê temperatura e umidade (DHT11) e luminosidade (LDR)
  e envia em formato CSV pela serial: temperatura,umidade,luminosidade
*/
#include <DHT.h>

#define PINO_DHT 2
#define TIPO_DHT DHT11
#define PINO_LDR A0

DHT dht(PINO_DHT, TIPO_DHT);

void setup() {
  Serial.begin(9600);
  dht.begin();
}

void loop() {
  float umidade = dht.readHumidity();
  float temperatura = dht.readTemperature();
  int luminosidade = analogRead(PINO_LDR);  // 0 a 1023

  if (isnan(umidade) || isnan(temperatura)) {
    Serial.println("ERRO_LEITURA");
  } else {
    Serial.print(temperatura, 1);
    Serial.print(",");
    Serial.print(umidade, 1);
    Serial.print(",");
    Serial.println(luminosidade);
  }

  delay(2000);  // uma leitura a cada 2 segundos
}
