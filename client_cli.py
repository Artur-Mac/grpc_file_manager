import os
import sys
import grpc
from client_core import FileManagerClient

def run_cli():
    core = FileManagerClient()
    
    print("=== SISTEMA DE ARQUIVOS gRPC (TERMINAL) ===")
    
    name = input("Digite seu nome de usuário: ").strip()
    if not name:
        print("Nome inválido.")
        return

    core.configure_client(name)

    try:
        print("Conectando ao servidor...")
        core.connect()
        print(f"Conectado! Seus downloads irão para: ./{core.download_dir}/")
    except Exception as e:
        print(f"Erro ao conectar: {e}")
        return

    while True:
        print("\n--- MENU ---")
        print("1. Listar Arquivos")
        print("2. Upload")
        print("3. Download")
        print("4. Sair")
        
        opt = input("Opção: ")

        if opt == '1':
            try:
                files = core.list_files()
                print("\nArquivos no Servidor:")
                for f in files:
                    print(f"- {f.name} ({f.size} bytes)")
            except Exception as e:
                print(f"Erro: {e}")

        elif opt == '2':
            path = input("Caminho do arquivo: ")
            if os.path.exists(path):
                print("Enviando...")
                try:
                    resp = core.upload_file(path)
                    print(f"Status: {resp.message}")
                except Exception as e:
                    print(f"Erro: {e}")
            else:
                print("Arquivo não encontrado.")

        elif opt == '3':
            fname = input("Nome do arquivo para baixar: ")
            print("Baixando...")
            try:
                saved_path = core.download_file(fname)
                print(f"Sucesso! Salvo em: {saved_path}")
            except Exception as e:
                print(f"Erro: {e}")

        elif opt == '4':
            print("Saindo...")
            break

if __name__ == "__main__":
    run_cli()