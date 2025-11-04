import requests
import json


class BlackJack:

    def __init__(self):
        self.deck_id = None
        self.jogador_mao = []
        self.dealer_mao = []

    def Criar_Baralho(self):
        url = "https://deckofcardsapi.com/api/deck/new/shuffle/?deck_count=1"
        response = requests.get(url)
        self.deck_id = response.json()['deck_id']

    def Comprar_cartas(self, quantidade):
        url = f"https://deckofcardsapi.com/api/deck/{self.deck_id}/draw/?count={quantidade}"
        response = requests.get(url)
        return response.json()['cards']

    def Calcular_valor_carta(self, carta):
        valor = carta["value"]
        if valor in ["JACK", "QUEEN", "KING"]:
            return 10
        elif valor == "ACE":
            return 11
        else:
            return int(valor)

    def Calcular_mao(self, cartas):
        total = 0
        ases = 0
        for carta in cartas:
            valor = self.Calcular_valor_carta(carta)
            total += valor

            if carta["value"] == "ACE":
                ases += 1

        while total > 21 and ases > 0:
            total -= 10
            ases -= 1

        return total

    def Iniciar_jogo(self):
        self.jogador_mao = self.Comprar_cartas(2)
        self.dealer_mao = self.Comprar_cartas(2)
        jogador_cartas_str = ", ".join([c['value'] for c in self.jogador_mao])

        print(
            f"Suas cartas: {jogador_cartas_str} (Total: {self.Calcular_mao(self.jogador_mao)})")
        print(
            f"Dealer mostra: {self.dealer_mao[0]['value']} (Valor: {self.Calcular_valor_carta(self.dealer_mao[0])})")

    def jogador_compra(self):
        nova_carta = self.Comprar_cartas(1)
        self.jogador_mao.extend(nova_carta)
        total = self.Calcular_mao(self.jogador_mao)
        if total > 21:
            return "estourou"

        print(total)
        return total

    def dealer_joga(self):
        while self.Calcular_mao(self.dealer_mao) < 17:
            self.dealer_mao.extend(self.Comprar_cartas(1))

        return self.Calcular_mao(self.dealer_mao)

    def determinar_vencedor(self):
        jogador_total = self.Calcular_mao(self.jogador_mao)
        dealer_total = self.Calcular_mao(self.dealer_mao)

        if jogador_total > 21:
            return f"Dealer vence! Você estourou com {jogador_total}"
        elif dealer_total > 21:
            return f"Você vence! Dealer estourou com {dealer_total}."
        elif jogador_total > dealer_total:
            return f"Você vence com {jogador_total}"
        elif dealer_total > jogador_total:
            return f"Dealer vence com {dealer_total}"
        else:
            return f"Empate! Dealer:{dealer_total} Jogador:{jogador_total}"


def jogar():
    print("\n" + "🎰"*5)
    print("   BEM-VINDO AO BLACKJACK!")
    print("🎰"*5)

    # Criar o jogo
    jogo = BlackJack()
    jogo.Criar_Baralho()
    jogo.Iniciar_jogo()

    # Verificar se jogador já tem 21
    if jogo.Calcular_mao(jogo.jogador_mao) == 21:
        print("\n🎉 BLACKJACK! Você tem 21!")
        jogo.dealer_joga()
        print(jogo.determinar_vencedor())
        return

    # Loop de compra de cartas
    while True:
        escolha = input("\n🎲 Deseja (c)omprar carta ou (p)arar? ").lower()
        if escolha == 'c':
            resultado = jogo.jogador_compra()

            if resultado == "estourou":
                print("\n💥 VOCÊ ESTOUROU! Perdeu o jogo.")
                print(jogo.determinar_vencedor())
                break
            elif resultado == 21:
                print("\n🎉 VOCÊ ATINGIU 21! Agora é a vez do Dealer!.")
                jogo.dealer_joga()
                print(jogo.determinar_vencedor())
                break
        elif escolha == 'p':
            print("\n✋ Você parou!")
            jogo.dealer_joga()
            print(jogo.determinar_vencedor())
            break

        else:
            print("❌ Opção inválida! Digite 'c' para comprar ou 'p' para parar.")

    # Perguntar se quer jogar novamente
    print("\n" + "="*50)
    jogar_novamente = input("\n🔄 Deseja jogar novamente? (s/n): ").lower()
    if jogar_novamente == 's':
        jogar()
    else:
        print("\n👋 Obrigado por jogar! Até a próxima! 🎰\n")


if __name__ == "__main__":
    jogar()
