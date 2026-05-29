import os
import shutil

# Definição dos nomes das pastas simuladas
pasta_origem = "documentos_importantes"
pasta_backup = "backup_sistema"

# Criando as pastas de teste caso elas não existam no seu computador
os.makedirs(pasta_origem, exist_ok=True)
os.makedirs(pasta_backup, exist_ok=True)

# Criando um arquivo fictício dentro da pasta de origem para termos o que copiar
arquivo_teste = os.path.join(pasta_origem, "relatorio_financeiro.txt")
with open(arquivo_teste, "w", encoding="utf-8") as f:
    f.write("Dados sigilosos e muito importantes da empresa.")

# --- INÍCIO DO PROCESSO DE BACKUP ---
print("Iniciando varredura para cópia de segurança...")

# Listando todos os arquivos da pasta de origem
arquivos = os.listdir(pasta_origem)

if not arquivos:
    print("Nenhum arquivo encontrado para realizar o backup.")
else:
    for nome_arquivo in arquivos:
        # Monta os caminhos completos dos arquivos
        caminho_original = os.path.join(pasta_origem, nome_arquivo)
        caminho_destino = os.path.join(pasta_backup, nome_arquivo)
        
        # Realiza a cópia do arquivo mantendo os metadados originais
        shutil.copy2(caminho_original, caminho_destino)
        print(f"✓ Arquivo '{nome_arquivo}' copiado com sucesso para '{pasta_backup}/'")
        
    print("\nBackup concluído com sucesso!")