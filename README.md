# 🎰 Projeto Blackjack em Python 🃏

Recentemente desenvolvi um projeto divertido e educativo: um jogo de Blackjack (21) totalmente em Python, integrando API externa e lógica de programação orientada a objetos. 💻

## 🧠 O que o projeto faz

O programa simula uma partida completa de Blackjack entre o jogador e o dealer. Ele utiliza a API pública Deck of Cards API para gerar e embaralhar um baralho real, trazendo mais realismo à experiência.

### ✨ Funcionalidades principais

- Criação automática de um baralho embaralhado via API
- Compra de cartas (jogador e dealer)
- Cálculo automático dos valores das mãos (com tratamento de Ás = 1 ou 11)
- Determinação do vencedor com base nas regras oficiais do Blackjack
- Loop interativo para jogar novamente

## 🧩 Tecnologias utilizadas

- Python 3
- Requests (para comunicação com a API)
- Paradigma de Programação Orientada a Objetos (POO)

## 🚀 Como rodar o projeto

1. Clone este repositório ou copie o arquivo `twentyone.py`
2. Instale as dependências:

```bash
   pip install requests
```

3. Execute o jogo:

```bash
   python Blackjack.py
```

4. Divirta-se jogando direto no terminal!

## 🧑‍💻 Estrutura do código

A classe principal `BlackJack` organiza toda a lógica:

- `Criar_Baralho()` → cria um novo baralho via API
- `Comprar_cartas()` → compra as cartas
- `Calcular_mao()` → calcula o valor total da mão
- `Iniciar_jogo()` → inicia uma nova partida
- `determinar_vencedor()` → exibe o resultado final

## 🏆 Aprendizados

Este projeto foi uma excelente oportunidade para:

- Praticar integração com APIs REST
- Reforçar conceitos de POO em Python
- Trabalhar lógica condicional e loops interativos
- Criar uma aplicação divertida e funcional com uma experiência de console amigável

## 📸 Preview

```
🎰🎰🎰🎰🎰 BEM-VINDO AO BLACKJACK! 🎰🎰🎰🎰🎰

Suas cartas: KING, ACE (Total: 21)
Dealer mostra: 8 (Valor: 8)
🎉 BLACKJACK! Você tem 21!
```

## 💬 Gostou?

Esse foi um projeto simples, mas cheio de aprendizado! Se quiser ver o código completo ou contribuir, deixe seu feedback nos comentários 👇 Vamos trocar ideias sobre projetos em Python e APIs! 🚀🐍
