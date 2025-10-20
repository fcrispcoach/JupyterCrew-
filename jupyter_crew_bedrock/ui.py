import ipywidgets as widgets
from IPython.display import display, HTML
import json

class BedrockCrewUI:
    def __init__(self, crew_magics):
        self.crew_magics = crew_magics
        self.create_interface()
    
    def create_interface(self):
        """Cria a interface de usuário interativa"""
        
        # Widgets principais
        self.task_input = widgets.Textarea(
            value='',
            placeholder='Digite sua tarefa aqui...\nEx: Analise os dados de vendas e identifique tendências...',
            description='Tarefa:',
            layout={'width': '90%', 'height': '120px'},
            style={'description_width': 'initial'}
        )
        
        self.agents_dropdown = widgets.SelectMultiple(
            options=self.crew_magics.crew_manager.get_available_agents(),
            description='Agentes:',
            layout={'width': '90%', 'height': '120px'},
            style={'description_width': 'initial'}
        )
        
        self.execute_btn = widgets.Button(
            description=' Executar com Bedrock',
            button_style='success',
            layout={'width': '200px'}
        )
        
        self.clear_btn = widgets.Button(
            description=' Limpar',
            button_style='warning',
            layout={'width': '100px'}
        )
        
        self.output_area = widgets.Output(
            layout={'width': '95%', 'height': '400px', 'border': '1px solid #ccc', 'overflow_y': 'auto'}
        )
        
        # Configura callbacks
        self.execute_btn.on_click(self.on_execute_click)
        self.clear_btn.on_click(self.on_clear_click)
        
        # Layout da interface
        self.interface = widgets.VBox([
            widgets.HTML("<h2> CREW AI com AWS Bedrock</h2>"),
            widgets.HTML("<p>Execute tarefas complexas com múltiplos agentes especializados</p>"),
            self.task_input,
            self.agents_dropdown,
            widgets.HBox([self.execute_btn, self.clear_btn]),
            widgets.HTML("<h4> Resultados:</h4>"),
            self.output_area
        ])
    
    def on_execute_click(self, b):
        """Callback do botão executar"""
        with self.output_area:
            self.output_area.clear_output()
            
            task = self.task_input.value.strip()
            if not task:
                print(" Por favor, digite uma tarefa.")
                return
            
            selected_agents = list(self.agents_dropdown.value)
            agents_str = ','.join(selected_agents) if selected_agents else None
            
            print("🔄 Iniciando execução...")
            
            # Executa via magic command
            try:
                if agents_str:
                    magic_cmd = f"--agents {agents_str} {task}"
                else:
                    magic_cmd = task
                
                self.crew_magics.crew(magic_cmd, task)
                
            except Exception as e:
                print(f" Erro durante execução: {str(e)}")
    
    def on_clear_click(self, b):
        """Callback do botão limpar"""
        self.task_input.value = ''
        with self.output_area:
            self.output_area.clear_output()
    
    def show(self):
        """Exibe a interface"""
        display(self.interface)

def create_crew_ui(ipython):
    """Função para criar a UI"""
    from .magics import BedrockCrewMagics
    crew_magics = BedrockCrewMagics(ipython)
    ui = BedrockCrewUI(crew_magics)
    ui.show()
    return ui