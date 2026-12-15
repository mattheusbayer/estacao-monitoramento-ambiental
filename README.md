# Estação de Monitoramento Ambiental 🌡️

Projeto escolar de robótica e IoT: um Arduino/ESP lê temperatura, umidade
(sensor DHT11) e luminosidade (sensor LDR) e envia os dados pela serial.
Um script em Python recebe, registra em CSV e mostra as leituras ao vivo.

## Arquitetura
```
DHT11 + LDR ──> Arduino/ESP (estacao.ino) ──serial USB──> Python (leitor.py) ──> dados.csv
```

## Hardware
- Arduino Uno ou ESP32
- Sensor DHT11 (temperatura e umidade)
- Sensor LDR + resistor de 10kΩ (luminosidade)
- Protoboard e jumpers

## Ligações
- DHT11: VCC no 5V, GND no GND, DATA no pino digital 2
- LDR: um terminal no 5V, o outro no A0 e no resistor de 10kΩ para o GND

## Como usar
1. Abra `estacao.ino` na Arduino IDE, instale a biblioteca DHT e envie para a placa.
2. Instale a dependência do Python: `pip install pyserial`
3. Rode: `python leitor.py COM3` (troque pela porta da sua placa)

## Autor
Matheus Bayer da Silva Olszewski — professor de robótica, programação e IA.
Projeto desenvolvido com alunos do Ensino Médio em Ibaiti-PR.
