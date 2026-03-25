import time

def mostrar_pergunta(pergunta, opcoes, resposta_correta):
    print("\n" + "="*30)
    print(pergunta)
    for i, opcao in enumerate(opcoes):
        print(f"{i + 1}) {opcao}")
    while True:
        try:
            escolha = int(input("\nDigite o número da sua resposta: "))
            if 1 <= escolha <= len(opcoes):
                if opcoes[escolha - 1] == resposta_correta:
                    print("✅ ACERTOU! Você é um mestre dos mares.")
                    return True
                else:
                    print(f"❌ ERROU! A resposta certa era: {resposta_correta}")
                    return False
            else:
                print("Opção inválida. Escolha um número da lista.")
        except ValueError:
            print("Por favor, digite apenas números.")

def iniciar_quiz():
    print("🏴‍☠️ BEM-VINDO AO QUIZ DE BLOX FRUITS! 🏴‍☠️")
    time.sleep(1)
    pontos = 0
    
    perguntas = [
        {
            "p": "Qual é o nível máximo atual do jogo?",
            "o": ["2450", "2550", "2600", "2300"],
            "r": "2550"
        },
        {
            "p": "Qual fruta é conhecida como a 'Rainha do PvP'?",
            "o": ["Giro", "Kilo", "Dough (Massa)", "Foguete"],
            "r": "Dough (Massa)"
        },
        {
            "p": "Onde você consegue o estilo de luta 'Electric Claw'?",
            "o": ["Primeiro Mar", "Segundo Mar", "Terceiro Mar (Tartaruga Flutuante)", "Skypiea"],
            "r": "Terceiro Mar (Tartaruga Flutuante)"
        }
    ]

    for item in perguntas:
        if mostrar_pergunta(item["p"], item["o"], item["r"]):
            pontos += 1
    
    print("\n" + "="*30)
    print(f"FIM DO JOGO! Sua pontuação final: {pontos}/{len(perguntas)}")
    if pontos == len(perguntas):
        print("Rank: REI DOS PIRATAS! 👑")
    else:
        print("Rank: Recruta da Marinha. Precisa treinar mais!")

if __name__ == "__main__":
    iniciar_quiz()
