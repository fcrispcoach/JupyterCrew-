#!/usr/bin/env python3
import sys
import subprocess
import os

def install_plugin():
    """Instala o plugin"""
    
    # Instala dependências
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-e", "."])
    
    # Configura AWS (instruções)
    print("\n Configuração AWS Bedrock:")
    print("1. Configure suas credenciais AWS:")
    print("   aws configure")
    print("   ou defina variáveis de ambiente:")
    print("   export AWS_ACCESS_KEY_ID=seu_access_key")
    print("   export AWS_SECRET_ACCESS_KEY=seu_secret_key")
    print("   export AWS_DEFAULT_REGION=us-east-1")
    print("\n2. Verifique se o Bedrock está ativado na sua conta AWS")
    print("3. Inicie o Jupyter e teste com:")
    print("   %load_ext jupyter_crew_bedrock")

if __name__ == "__main__":
    install_plugin()