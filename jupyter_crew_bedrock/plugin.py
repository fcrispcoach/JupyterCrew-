from IPython import get_ipython

class BedrockCrewPlugin:
    def __init__(self):
        self.name = "jupyter-crew-bedrock"
    
    def load_ipython_extension(self, ipython):
        """Carrega como extensão do IPython"""
        from .magics import load_ipython_extension
        return load_ipython_extension(ipython)

def load_ipython_extension(ipython=None):
    """Função principal para carregar a extensão"""
    if ipython is None:
        ipython = get_ipython()
    
    plugin = BedrockCrewPlugin()
    plugin.load_ipython_extension(ipython)
    return plugin