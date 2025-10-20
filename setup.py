from setuptools import setup, find_packages

setup(
    name='jupyter-crew-bedrock',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'boto3>=1.34.0',
        'crewai>=0.28.0',
        'ipywidgets>=8.0.0',
        'ipython>=8.0.0',
        'notebook>=6.0.0',
        'pandas>=1.5.0',
        'nest-asyncio>=1.5.0'
    ],
    description='Jupyter Plugin with CREW AI using AWS Bedrock Claude 3.5 Sonnet',
    author='Seu Nome',
    author_email='seu@email.com',
    url='https://github.com/seuusuario/jupyter-crew-bedrock',
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'Topic :: Scientific/Engineering :: Artificial Intelligence',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3.8+',
    ],
    keywords='jupyter plugin crewai aws bedrock',
    python_requires='>=3.8',
)