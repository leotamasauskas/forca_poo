# Jogo da Forca - POO 🎮

Bem-vindo ao repositório do **Jogo da Forca** desenvolvido em Python.
Este projeto foi construído para a disciplina de **Paradigmas de Linguagem de Programação** da UFPA, aplicando estritamente as métricas e os padrões de **Programação Orientada a Objetos (POO)**.

## 👨‍💻 Desenvolvedores
- **ARTHUR DA SILVA RODRIGUES**
- **LEONARDO DE OLIVEIRA TAMASAUSKAS**

## 🏗️ Arquitetura e Padrões (POO)
Este projeto foi estruturado seguindo o padrão **MVC (Model-View-Controller)** e o padrão **Repository** para persistência, garantindo Baixo Acoplamento e Alta Coesão. 
Foram aplicados os seguintes conceitos:
- **Encapsulamento:** Proteção total dos estados internos das classes (atributos privados).
- **Herança e Polimorfismo:** Classes de interface herdam de uma classe Abstrata `Tela`. Tratamento hierárquico de exceções com `ExcecaoJogo`.
- **Tratamento de Exceções:** Validações robustas que previnem crash do sistema ao digitar números ou caracteres especiais.
- **Persistência de Dados:** Uso de JSON para salvar Rankings e Estatísticas de jogadores localmente que sobrevivem ao fechamento da aplicação.

*(A documentação arquitetural completa encontra-se na pasta `docs/DOCUMENTACAO.md`)*.

## 🚀 Funcionalidades
- **Modo 1 Jogador (Singleplayer):** Palavras sorteadas de um banco de categorias aleatórias.
- **Modo 2 Jogadores (Multiplayer Local):** O jogador 1 digita a palavra e a dica (ocultas) para o jogador 2 adivinhar.
- **Níveis de Dificuldade:** Fácil (7 tentativas), Médio (6 tentativas) e Difícil (5 tentativas).
- **Teclado Virtual Vetorial:** Interface responsiva desenhada em Tkinter, aceitando cliques e digitação no teclado físico simultaneamente.
- **Ranking Histórico:** Visualização dos melhores jogadores com base nos pontos totais e vitórias acumuladas.

---

## 🛠️ Como Executar o Jogo

O jogo foi feito utilizando bibliotecas nativas da linguagem **Python**. Não é necessário instalar bibliotecas externas pesadas.

### 1. Pré-requisitos
- Ter o **Python 3.x** instalado na sua máquina. 
*(Para baixar, acesse [python.org](https://www.python.org/downloads/))*

### 2. Rodando o Jogo
Abra o seu terminal (CMD, PowerShell ou o terminal do VSCode), navegue até a pasta do projeto e execute:

```bash
# Clone este repositório
git clone https://github.com/leotamasauskas/forca_poo.git

# Entre na pasta do projeto
cd forca_poo

# Execute o arquivo principal
python main.py
```

### 3. Jogando
- Na primeira tela, insira o seu nome de jogador. O nome será usado para registrar sua pontuação.
- Escolha a dificuldade e clique no botão do modo de jogo desejado.
- Utilize o seu teclado (físico ou os botões na tela) para escolher as letras.
- Cuidado com o número de tentativas restantes! 

Bom jogo! 💀
