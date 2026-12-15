"""Lê os dados da estação ambiental pela serial e grava em CSV com data/hora.

Uso: python leitor.py COM3   (Windows)
     python leitor.py /dev/ttyUSB0   (Linux)
"""

import csv
import sys
from datetime import datetime

try:
    import serial
except ImportError:
    sys.exit("Instale a dependência: pip install pyserial")


def main() -> None:
    porta = sys.argv[1] if len(sys.argv) > 1 else "COM3"
    conexao = serial.Serial(porta, 9600, timeout=5)
    print(f"Lendo de {porta}. Ctrl+C para parar.")

    with open("dados.csv", "a", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        if arquivo.tell() == 0:
            escritor.writerow(["data_hora", "temperatura_c", "umidade_pct", "luminosidade"])

        while True:
            linha = conexao.readline().decode("utf-8", errors="ignore").strip()
            if not linha or linha == "ERRO_LEITURA":
                continue
            partes = linha.split(",")
            if len(partes) != 3:
                continue
            agora = datetime.now().isoformat(timespec="seconds")
            escritor.writerow([agora, *partes])
            arquivo.flush()
            print(f"{agora}  {partes[0]}°C  {partes[1]}%  luz={partes[2]}")


if __name__ == "__main__":
    main()
