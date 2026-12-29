# Chess_Reinforcement_Learning

Um ambiente de xadrez para aprendizado por reforço, onde um agente
aprende a jogar contra oponentes fixos (aleatório, guloso, Stockfish).


## Objetivo

Treinar o agente para jogar xadrez através da biblioteca `python-chess` para lógica do jog e o gymnasium para desenvolver
o ambiente


## Estrutura do Projeto

├── pyproject.toml          # Dependências (gerenciado pelo uv)
├── python-version          # Dependências (gerenciado pelo uv)
├── uv.lock                 # Lockfile do uv
├── README.md
├── .gitignore
├── src/
│   └── chess_reinforcement_learning/
│       ├── __init__.py
│       ├── env.py          # Ambiente Gymnasium
│       ├── agents.py       # Agentes e Oponentes
│       ├── train.py        # Script de treinamento 
│       ├── play.py         # Script para jogar contra o agente treinado
│       └── utils.py