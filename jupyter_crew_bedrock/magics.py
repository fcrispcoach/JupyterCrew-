# jupyter_crew_bedrock/magics.py
from IPython.core.magic import Magics, magics_class, cell_magic, line_magic
from IPython.core.magic_arguments import magic_arguments, argument, parse_argstring
from IPython.display import display, HTML, Markdown

@magics_class
class BedrockCrewMagics(Magics):
    def __init__(self, shell):
        super(BedrockCrewMagics, self).__init__(shell)
        self.setup_crew_manager()
    
    def setup_crew_manager(self):
        """Configura o gerenciador CREW"""
        try:
            from .bedrock_crew import BedrockCrewManager
            self.crew_manager = BedrockCrewManager()
            print("Crew Manager configurado com AWS Bedrock e CrewAI")
            print("Agentes CrewAI carregados: analista_dados, pesquisador, dev_python, estrategista")
        except Exception as e:
            print(f"Erro ao configurar Crew Manager: {e}")
            print("Verifique: 1) Credenciais AWS 2) Acesso Bedrock 3) CrewAI instalado")
            self.crew_manager = None
    
    @cell_magic
    @magic_arguments()
    @argument('--agents', '-a', type=str, help='Agentes a usar (vírgula separada)')
    @argument('task', type=str, nargs='*', help='Descrição da tarefa')
    def crew(self, line, cell=None):
        """Magic command para executar tarefas com CREW AI"""
        if self.crew_manager is None:
            display(HTML("""
            <div style='color: red; padding: 10px; border: 1px solid red; border-radius: 5px;'>
            Crew Manager não configurado. 
            Verifique: 
            1. Credenciais AWS configuradas
            2. Acesso ao AWS Bedrock ativado
            3. CrewAI instalado (pip install crewai)
            </div>
            """))
            return
        
        args = parse_argstring(self.crew, line)
        
        # Obtém a descrição da tarefa
        task_description = ' '.join(args.task) if args.task else cell
        
        if not task_description:
            display(HTML("<div style='color: red;'>Forneça uma descrição da tarefa</div>"))
            return
        
        # Parse agents
        agents = args.agents.split(',') if args.agents else ['pesquisador']
        
        # Coleta contexto do notebook
        context = self._collect_notebook_context()
        
        # Executa a tarefa
        try:
            display(HTML(f"""
            <div style='background: #e3f2fd; padding: 15px; border-radius: 8px; border-left: 4px solid #2196f3;'>
            <h3>Iniciando CREW AI</h3>
            <p><strong>Tarefa:</strong> {task_description}</p>
            <p><strong>Agentes CrewAI:</strong> {', '.join(agents)}</p>
            <p><strong>Tecnologia:</strong> CrewAI + AWS Bedrock Claude 3.5 Sonnet</p>
            </div>
            """))
            
            result = self.crew_manager.execute_task(
                task_description=task_description,
                agent_names=agents,
                context_data=context
            )
            
            # Exibe o resultado
            display(Markdown(f"# Resultado do CREW AI\n\n{result}"))
            
        except Exception as e:
            display(HTML(f"""
            <div style='color: red; padding: 10px; border: 1px solid red; border-radius: 5px;'>
            Erro na execução: {str(e)}
            </div>
            """))
    
    @line_magic
    def crew_agents(self, line):
        """Lista agentes disponíveis"""
        if self.crew_manager is None:
            display(HTML("<div style='color: red;'> Crew Manager não configurado</div>"))
            return
        
        agents = self.crew_manager.get_available_agents()
        
        display(HTML("""
        <div style='background: #f3e5f5; padding: 20px; border-radius: 10px;'>
        <h2> Agentes CREW AI Disponíveis</h2>
        <p><strong>Tecnologia:</strong> CrewAI + AWS Bedrock Claude 3.5 Sonnet</p>
        <p>Use: <code>%%crew --agents nome_agente 'sua tarefa'</code></p>
        """))
        
        for agent_name in agents:
            agent = self.crew_manager.agents[agent_name]
            
            display(HTML(f"""
            <div style="border: 2px solid #ddd; padding: 15px; margin: 10px; border-radius: 8px; background: white;">
                <h3>🔧 {agent.role}</h3>
                <p><strong> Objetivo:</strong> {agent.goal}</p>
                <p><strong> Especialidade:</strong> {agent.backstory[:100]}...</p>
                <p><strong> Uso:</strong> <code>%%crew --agents {agent_name} 'sua tarefa aqui'</code></p>
            </div>
            """))
        
        display(HTML("</div>"))
    
    def _collect_notebook_context(self):
        """Coleta contexto do notebook atual"""
        context = {
            'dataframes': {},
            'variables': {}
        }
        
        if hasattr(self, 'shell') and self.shell:
            for var_name, var_value in self.shell.user_ns.items():
                if not var_name.startswith('_'):
                    if hasattr(var_value, 'shape'):
                        context['dataframes'][var_name] = var_value
                    elif not callable(var_value):
                        context['variables'][var_name] = var_value
        
        return context

def load_ipython_extension(ipython):
    """Carrega a extensão no IPython"""
    magics = BedrockCrewMagics(ipython)
    ipython.register_magics(magics)
    print("   CREW AI Bedrock Plugin carregado com sucesso!")
    print("   Tecnologia: CrewAI + AWS Bedrock Claude 3.5 Sonnet")
    print("   Comandos disponíveis:")
    print("   - %crew_agents : Lista agentes CrewAI")
    print("   - %%crew : Executa tarefas com múltiplos agentes")
    return magics