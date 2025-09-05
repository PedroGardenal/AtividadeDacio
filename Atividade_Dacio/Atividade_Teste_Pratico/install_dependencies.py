#!/usr/bin/env python3
"""
Instalar dependências para os testes funcionais
"""

import subprocess
import sys

def install_dependencies():
    """Instalar dependências do projeto"""
    print("Instalando dependências...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependências instaladas com sucesso!")
        print("Agora você pode executar: python test_login_functional.py")
    except subprocess.CalledProcessError as e:
        print(f"✗ Erro ao instalar dependências: {e}")

if __name__ == "__main__":
    install_dependencies()
