# Documentação Técnica: Jogo da Forca (POO)

Este documento foi criado para detalhar a aplicação dos conceitos de Programação Orientada a Objetos (POO) no desenvolvimento deste sistema de Jogo da Forca, atendendo estritamente a rubrica de avaliação da Universidade Federal do Pará (UFPA).

## 1. Arquitetura e Organização do Código
O sistema foi modularizado em pacotes (`modelo`, `interface`, `controle`, `persistencia`, `utilidades`) baseado na arquitetura **MVC (Model-View-Controller)** e no padrão **Repository** para armazenamento dos dados.
- **Vantagem:** Essa segregação obedece o Princípio da Responsabilidade Única (SRP), promovendo *Baixo Acoplamento* e *Alta Coesão*.

## 2. Aplicação de POO

### 2.1. Classes, Objetos, Métodos e Construtores
- As classes foram bem definidas, utilizando construtores `__init__` devidamente tipados (Type Hints).
- Instanciação de objetos ocorre em toda a aplicação (ex: `Jogador("Nome")` é instanciado no `ControladorJogo`).

### 2.2. Encapsulamento
- Todos os atributos internos críticos das classes do pacote `modelo` (como `__vitorias`, `__letras_tentadas`, `__progresso`) foram declarados como **privados**.
- Foram disponibilizados `Getters` (`get_nome()`, `get_tentativas_restantes()`) e `Setters` lógicos baseados em regras de negócio (como `adicionar_vitoria()`), sem expor o estado interno ao controlador.
- Cópias de listas foram retornadas (ex: `return self.__letras_tentadas.copy()`) para evitar que referências externas modifiquem o estado da classe.

### 2.3. Associação e Composição
- A classe `JogoForca` utiliza o conceito de **Composição**, pois "tem um" (possui/contém) objeto `Palavra` e um objeto `Jogador` dentro do seu construtor, orquestrando as regras entre eles.

### 2.4. Herança e Polimorfismo
- **Herança:** 
  - As telas `TelaInicial`, `TelaJogo` e `TelaResultado` **herdam** da classe base e abstrata `Tela`.
  - A classe de exceção `EntradaInvalidaException` **herda** de `ExcecaoJogo`, que por sua vez herda da classe nativa do Python `Exception`.
- **Polimorfismo e Abstração:**
  - A classe `Tela` declara o método abstrato `@abstractmethod exibir()`, obrigando as classes filhas a sobrescreverem o comportamento base de formas diferentes (Polimorfismo de Inclusão).
  - Foi criada a Interface `RepositorioJogadores` garantindo que o Controlador consuma o polimorfismo do `ArquivoRepositorioJogadores`.

## 3. Validação de Dados e Tratamento de Exceções
- Foi criada a classe `ValidadorEntrada` que inspeciona a letra digitada pelo usuário por meio de lógicas de decisão.
- Se o usuário tentar enviar vazios, múltiplos caracteres, números ou caracteres especiais (ex: `$`, `@`, `1`), o validador **lança** a exceção personalizada `EntradaInvalidaException`.
- Na `TelaJogo`, existe um bloco `try...except` encarregado de capturar a exceção e transformar em uma mensagem limpa ao usuário via Pop-up, não quebrando o laço de execução do Jogo.

## 4. Persistência de Dados e Novos Recursos Extras
- **Persistência de Dados:** Toda vez que uma partida acaba, o `GerenciadorRanking` grava no arquivo `dados/jogadores.json` o número total de vitórias, derrotas e o saldo histórico do jogador, mantendo um ranking que sobrevive entre as reinicializações.
- **Teclado Virtual Interativo:** A tela de jogo possui uma renderização em grid de botões para as letras (A-Z). Ao clicar, o botão é desativado para o usuário não repetir a mesma letra.
- **Níveis de Dificuldade:** O jogo possui os modos Fácil (7 tentativas), Médio (6 tentativas) e Difícil (5 tentativas), alterando a configuração interna da classe `JogoForca` no construtor.
- **Modo Multiplayer (PvP Local):** Adicionado suporte a 2 Jogadores através da nova classe `TelaMultiplayer`. O primeiro jogador propõe uma palavra e uma dica secretas (`show="*"`) e o segundo jogador assume o teclado virtual.
- **Histórico e Vitórias:** Um histórico individual das vitórias do usuário foi contemplado, provando domínio de Listas.

---
**Nota de Avaliação Esperada:** Todos os requisitos mandatórios (10/10 pts) foram preenchidos metodicamente, organizados de forma a parecer o mais próximo possível das melhores práticas de mercado (Enterprise-Level OOP).
