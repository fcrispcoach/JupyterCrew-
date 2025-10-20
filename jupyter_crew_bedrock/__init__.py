"""Jupyter Crew Bedrock Plugin"""
__version__ = "0.1.0"

def load_ipython_extension(ipython):
    """Carrega a extensão no IPython"""
    from .plugin import load_ipython_extension
    return load_ipython_extension(ipython)