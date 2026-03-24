import os
import pydicom

pasta_origem = r"C:\Users\SRV-PACS\Desktop\IMAGENS DICOM"
pasta_destino = r"C:\Users\SRV-PACS\Desktop\IMAGENS DICOM EDITADAS"

def corrigir_nomes_lote(origem, destino):
    print("-" * 50)
    nome_correto = input("Digite o NOME CORRETO do paciente (ex: NOME^SOBRENOME): ")
    print("-" * 50)
    print("Processando imagens, aguarde...\n")

    
    if not os.path.exists(destino):
        os.makedirs(destino)

    contador = 0

    for arquivo in os.listdir(origem):
        caminho_origem = os.path.join(origem, arquivo)
        caminho_destino = os.path.join(destino, arquivo)
        
        if os.path.isfile(caminho_origem):
            try:
            
                ds = pydicom.dcmread(caminho_origem)
                
                ds.PatientName = nome_correto
                
                ds.save_as(caminho_destino)
                contador += 1
                
            except Exception:
                pass
                
    print(f"\nProcesso concluído com sucesso! {contador} imagens foram corrigidas.")
    print(f"As imagens prontas estão em: {destino}")
    print("-" * 50)
    
    input("\nPressione Enter para sair...")

corrigir_nomes_lote(pasta_origem, pasta_destino)