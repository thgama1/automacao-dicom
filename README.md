# DICOM Batch Editor

Este é um script de automação desenvolvido em Python para resolver um problema comum no dia a dia do suporte de TI em centros de diagnóstico por imagem: a correção em lote de erros de digitação nos metadados de exames DICOM (como Tomografias, Raio X, US).

Quando ocorrem erros de digitação na entrada do paciente e as imagens são geradas com o nome incorreto, alterar manualmente a tag `PatientName` em exames com centenas de fatias (imagens) torna-se inviável. Este script automatiza esse processo, lendo e corrigindo o nome do paciente em todos os arquivos de uma pasta em questão de segundos.

## Funcionalidades
- Varredura automática de diretórios em busca de arquivos de imagem médica.
- Identificação e leitura de arquivos utilizando o padrão DICOM.
- Edição em lote da tag `PatientName` sem corromper as imagens originais.
- Salva os arquivos corrigidos em um diretório de saída seguro, mantendo o exame original intacto caso haja falhas.

## Tecnologias Utilizadas
- **Python**
- **pydicom** (Biblioteca para manipulação de arquivos DICOM)
- **os** (Biblioteca nativa do Python para manipulação de caminhos e arquivos do sistema operacional)

## Como Utilizar
1. Instale as dependências necessárias executando: `pip install pydicom`.
2. Configure os caminhos de `pasta_origem` e `pasta_destino` no código para os diretórios do seu servidor ou computador.
3. Insira os arquivos com o nome incorreto na pasta de origem.
4. Execute o script: `python scriptdicom.py`.
5. O terminal solicitará o nome correto do paciente (Padrão: `NOME^SOBRENOME`).
6. As imagens corrigidas serão geradas automaticamente na pasta de destino prontas para envio ao PACS.

---
**Autor:** Thiago Gama Marçal
