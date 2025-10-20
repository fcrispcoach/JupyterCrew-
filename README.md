# Jupyter Crew Bedrock Plugin

<div align="center">

**Plugin para Jupyter Notebook que integra CrewAI multi-agente com AWS Bedrock Claude 3.5 Sonnet**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)](https://jupyter.org)
[![CrewAI](https://img.shields.io/badge/CrewAI-Multi--Agent-green)](https://crewai.com)
[![AWS Bedrock](https://img.shields.io/badge/AWS-Bedrock-ff9900)](https://aws.amazon.com/bedrock)

</div>

## Sobre o Projeto

Um plugin nativo para Jupyter Notebook que transforma seu ambiente de análise em uma plataforma colaborativa onde múltiplos agentes AI especializados trabalham juntos para resolver problemas complexos.

### Características Principais

- **Multi-Agente**: 4 agentes especializados trabalhando em colaboração
- **Integração Nativa**: Magic commands do Jupyter (`%crew`, `%%crew`)
- **Enterprise-Grade**: AWS Bedrock com Claude 3.5 Sonnet
- **Código Executável**: Gera código Python pronto para usar
- **Context-Aware**: Acessa variáveis e DataFrames do notebook

## Instalação

### Pré-requisitos

- Python 3.8+
- Jupyter Notebook
- Conta AWS com acesso ao Bedrock
- Credenciais AWS configuradas

### 1. Clone o Repositório

```bash
git clone https://github.com/seu-usuario/jupyter-crew-bedrock-plugin.git
cd jupyter-crew-bedrock-plugin
```

### Instale as Dependências

```bash
pip install -r requirements.txt
```

### Instale o Plugin

```bash
pip install -e .
```

### Configure as Credenciais AWS

```bash
export AWS_ACCESS_KEY_ID="sua-access-key"
export AWS_SECRET_ACCESS_KEY="sua-secret-key"
export AWS_DEFAULT_REGION="us-east-1"
```

## Como Usar
### Carregue o Plugin no Jupyter

```bash
%load_ext jupyter_crew_bedrock
```

###  Liste os Agentes Disponíveis

```bash
%crew_agents
```

###  Execute Tarefas com os Agentes

```bash
import pandas as pd
import numpy as np

# Crie alguns dados de exemplo
vendas_data = pd.DataFrame({
    'produto': ['Notebook', 'Tablet', 'Smartphone'] * 10,
    'regiao': ['Norte', 'Sul', 'Leste', 'Oeste'] * 7,
    'vendas': np.random.randint(1000, 5000, 30),
    'custo': np.random.randint(500, 2000, 30)
})
vendas_data['lucro'] = vendas_data['vendas'] - vendas_data['custo']

print("Dados criados!")
```

### Na célula posterior execute:

```bash
%%crew --agents analista_dados,dev_python
Analise o DataFrame 'vendas_data' e:
1. Identifique os produtos mais lucrativos
2. Calcule métricas por região
3. Crie funções Python para análise automatizada
4. Sugira visualizações apropriadas

Inclua código executável e explique os insights.
```

