# jupyter_crew_bedrock/bedrock_crew.py
import warnings
import os
# Suprime warnings do Pydantic
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic")
warnings.filterwarnings("ignore", message=".*Mixing V1 models and V2 models.*")

import boto3
import json
from crewai import Agent, Task, Crew
from IPython.display import display, Markdown, HTML

# Configuração para evitar problemas com OpenAI
os.environ["OPENAI_API_KEY"] = "sk-dummy"

class BedrockCrewManager:
    def __init__(self, region_name='us-east-1'):
        self.region_name = region_name
        self.setup_bedrock()
        self.setup_agents()
    
    def setup_bedrock(self):
        """Configura o AWS Bedrock"""
        try:
            self.client = boto3.client('bedrock-runtime', region_name=self.region_name)
            print(f"AWS Bedrock Claude 3.5 Sonnet configurado - Região: {self.region_name}")
        except Exception as e:
            raise Exception(f"Erro ao configurar AWS Bedrock: {e}")
    
    def _call_bedrock(self, prompt):
        """Função para chamar o Bedrock diretamente"""
        try:
            body = json.dumps({
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 4000,
                "temperature": 0.1,
                "messages": [{"role": "user", "content": prompt}]
            })
            
            response = self.client.invoke_model(
                modelId="anthropic.claude-3-5-sonnet-20240620-v1:0",
                body=body
            )
            
            response_body = json.loads(response['body'].read())
            return response_body['content'][0]['text']
            
        except Exception as e:
            raise Exception(f"Erro ao chamar Bedrock: {e}")
    
    def setup_agents(self):
        """Configura os agentes CrewAI"""
        
        # Agente Analista de Dados
        self.data_analyst = Agent(
            role='Analista de Dados Senior',
            goal='Analisar dados, identificar padrões e gerar insights acionáveis',
            backstory="Você é um cientista de dados experiente especializado em análise estatística, visualização de dados e machine learning.",
            verbose=True,
            allow_delegation=False
        )
        
        # Agente Pesquisador Técnico
        self.researcher = Agent(
            role='Pesquisador Técnico',
            goal='Pesquisar e sintetizar informações técnicas de forma clara e organizada',
            backstory="Você é um pesquisador técnico com experiência em documentação científica.",
            verbose=True,
            allow_delegation=False
        )
        
        # Agente Desenvolvedor Python
        self.python_dev = Agent(
            role='Desenvolvedor Python Senior',
            goal='Escrever código Python limpo, eficiente e bem documentado',
            backstory="Você é um engenheiro de software experiente em Python.",
            verbose=True,
            allow_delegation=False
        )
        
        # Agente Estrategista de Negócios
        self.business_strategist = Agent(
            role='Estrategista de Negócios',
            goal='Transformar insights técnicos em estratégias de negócio',
            backstory="Você é um estrategista com experiência em análise de dados.",
            verbose=True,
            allow_delegation=False
        )
        
        # Mapeamento de agentes
        self.agents = {
            'analista_dados': self.data_analyst,
            'pesquisador': self.researcher, 
            'dev_python': self.python_dev,
            'estrategista': self.business_strategist
        }
    
    def execute_task(self, task_description, agent_names=None, context_data=None):
        """Executa uma tarefa usando CrewAI + Bedrock"""
        
        if agent_names is None:
            agent_names = ['pesquisador']
        
        selected_agents = [self.agents[name] for name in agent_names if name in self.agents]
        
        if not selected_agents:
            raise ValueError(f"Nenhum agente válido. Disponíveis: {list(self.agents.keys())}")
        
        context_info = self._prepare_context(context_data)
        
        tasks = []
        for agent in selected_agents:
            task_desc = f"""
            TAREFA: {task_description}
            CONTEXTO: {context_info}
            INSTRUÇÕES PARA {agent.role}:
            - Use sua expertise: {agent.goal}
            - Seja detalhado e prático
            - Use Markdown
            - Responda em português
            """
            
            task = Task(
                description=task_desc,
                agent=agent,
                expected_output=f"Contribuição do {agent.role}",
                async_execution=False
            )
            tasks.append(task)
        
        crew = Crew(
            agents=selected_agents,
            tasks=tasks,
            verbose=True
        )
        
        display(HTML("<div style='color: blue; font-weight: bold; padding: 10px; border-left: 4px solid blue; background: #e3f2fd;'>🚀 Executando CREW AI com AWS Bedrock Claude 3.5 Sonnet...</div>"))
        
        try:
            result = crew.kickoff()
            display(HTML("<div style='color: green; font-weight: bold; padding: 10px; border-left: 4px solid green; background: #e8f5e8;'>✅ CREW AI concluído com sucesso!</div>"))
            return result
        except Exception as e:
            display(HTML("<div style='color: orange; font-weight: bold; padding: 10px; border-left: 4px solid orange; background: #fff3e0;'>⚠️ Usando Bedrock direto...</div>"))
            return self._fallback_bedrock(task_description, agent_names, context_info)
    
    def _fallback_bedrock(self, task_description, agent_names, context_info):
        """Fallback usando Bedrock diretamente"""
        agent_roles = [self.agents[name].role for name in agent_names]
        
        prompt = f"""
        EQUIPE: {', '.join(agent_roles)}
        TAREFA: {task_description}
        CONTEXTO: {context_info}
        INSTRUÇÕES: Aja como uma equipe de especialistas, cada um contribuindo com sua perspectiva.
        """
        
        return self._call_bedrock(prompt)
    
    def _prepare_context(self, context_data):
        """Prepara contexto dos dados"""
        if not context_data or not context_data.get('dataframes'):
            return "Contexto: DataFrames disponíveis no notebook."
        
        try:
            dataframes = []
            for df_name, df in context_data['dataframes'].items():
                if hasattr(df, 'shape'):
                    dataframes.append(f"- {df_name}: {df.shape[0]} linhas, {df.shape[1]} colunas")
            
            if dataframes:
                return "DataFrames disponíveis:\n" + "\n".join(dataframes)
            else:
                return "Contexto: DataFrames disponíveis."
                
        except:
            return "Contexto: Dados disponíveis."
    
    def get_available_agents(self):
        return list(self.agents.keys())