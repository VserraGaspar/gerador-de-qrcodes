import pandas as pd
import qrcode
import os

# Criar pasta de QR codes se não existir
os.makedirs("qrcodes", exist_ok=True)

# Ler planilha
dados = pd.read_csv("relatorios.csv")

# Gerar QR Codes
for _, linha in dados.iterrows():
    id_eq = linha['ID']
    nome_eq = linha['Nome']
    link = linha['Link']

    qr = qrcode.make(link)
    filename = f"{id_eq} - {nome_eq}.png".replace("/", "-").replace("\\", "-")
    qr.save(f"qrcodes/{filename}")
    print(f"QR Code gerado para {id_eq} - {nome_eq}")
