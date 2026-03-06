import time
import random

def esperar(texto, seg=0.5):
    print(texto)
    time.sleep(seg)

# ===================== HISTÓRIA =====================
print("===========================================")
print("🎤 O DESAPARECIMENTO DE TRAVIS SCOTT 🎤")
print("===========================================\n")
esperar("O maior festival de rap da América Latina está prestes a começar...")
esperar("Travis Scott, a atração principal, desapareceu minutos antes do show!")
esperar("Você é o detetive chamado para resolver o caso antes que o evento seja cancelado.\n")

input("Pressione ENTER para ver os principais suspeitos...\n")

# ===================== SUSPEITOS =====================
suspeitos = {
    "Leonardo": {
        "descricao": "Técnico de som. Discutiu com Travis durante o ensaio sobre o volume dos microfones.",
        "culpado": True
    },
    "Maya": {
        "descricao": "Assistente pessoal. Organiza a agenda de Travis, mas anda sobrecarregada.",
        "culpado": False
    },
    "Anderson": {
        "descricao": "Segurança. Ex-lutador, fiel à equipe, mas foi visto em uma ligação suspeita.",
        "culpado": False
    },
    "Kenye": {
        "descricao": "Concorrente. Sempre teve inveja do sucesso de Travis.",
        "culpado": False
    },
    "Mike": {
        "descricao": "Produtor musical. Responsável pelo som e palco. Nervoso com a pressão do evento.",
        "culpado": False
    },
    "Otavio": {
        "descricao": "Fã. Ganhou acesso VIP no meet & greet, mas foi visto próximo ao camarim.",
        "culpado": False
    }
}

# MOSTRA OS SUSPEITOS
print("============================")
print(" PRINCIPAIS SUSPEITOS:")
print("============================\n")
for nome, dados in suspeitos.items():
    esperar(f"- {nome}: {dados['descricao']}", 0.5)
esperar("\nEssas são as pessoas que estavam nos bastidores momentos antes do desaparecimento...\n", 2)

input("Pressione ENTER para iniciar a investigação.\n")

# ===================== PISTAS =====================
todas_as_pistas = [
    [
        "Um copo com calmante foi encontrado no camarim de Travis.",
        "Um crachá de técnico com o nome 'Leonardo' estava jogado perto da mesa de som.",
        "A câmera de segurança do camarim foi desligada 5 minutos antes do desaparecimento."
    ],
    [
        "Travis foi visto discutindo com Leonardo nos bastidores.",
        "Um bilhete dizia: 'Sem mim, esse show não acontece'.",
        "Um microfone sabotado foi encontrado no palco principal."
    ],
    [
        "O celular de Travis foi achado no banheiro, com a tela rachada e mensagens apagadas.",
        "Um cabo de som cortado estava ao lado da mesa técnica.",
        "Anderson foi visto saindo apressado da área VIP minutos antes do desaparecimento."
    ],
    [
        "Kenye postou uma indireta nas redes sociais: 'Sem mim, o palco é vazio'.",
        "O produtor Mike foi flagrado discutindo sobre atrasos e falhas de som.",
        "Maya deixou o crachá dela no camarim de Travis, o que levantou suspeitas."
    ]
]

# Escolhe um conjunto de pistas aleatoriamente
pistas = random.choice(todas_as_pistas)

pontuacao = 100
pistas_usadas = 0
tentativas = 3  
pistas_descobertas = []

# ===================== INÍCIO DA INVESTIGAÇÃO =====================
print("============================")
print(" INVESTIGAÇÃO INICIADA!")
print("=====================================================")
print("Você tem 100 pontos. Cada pista custa 10 pontos.")
print("Use as pistas com sabedoria e tente descobrir quem sequestrou Travis Scott!")
print("================================================================================\n")

# ===================== LOOP PRINCIPAL =====================
while True:
    print(f"\nPontuação: {pontuacao} | Pistas usadas: {pistas_usadas}/3 | Tentativas restantes: {tentativas}")
    print("1 - Ver nova pista (-10 pontos)")
    print("2 - Acusar alguém")
    print("3 - Ver pistas já descobertas")
    print("4 - Sair da investigação")
    opc = input("> ")

    if opc == "1":
        if pistas_usadas < 3:
            pista = pistas[pistas_usadas]
            print("\n========================================================================================")
            print(f"🔎 Pista {pistas_usadas + 1}: {pista}")
            print("========================================================================================\n")
            pistas_descobertas.append(pista)
            pistas_usadas += 1
            pontuacao -= 10
        else:
            print("\n==============================================")
            print("Você já usou todas as pistas disponíveis.")
            print("==============================================\n")
    
    elif opc == "2":
        if tentativas == 0:
            print("\n===========================================================")
            print("🚫 Você esgotou suas chances! O caso será arquivado...")
            print("===========================================================\n")
            break

        print("\nSuspeitos:")
        for nome in suspeitos.keys():
            print("-", nome)
        nome = input("\nQuem você acusa? ").capitalize()
        if nome in suspeitos:
            if suspeitos[nome]["culpado"]:
                print("\n==============================================================================================")
                print("✅ Correto! Leonardo dopou Travis e o trancou na tenda de som!")
                print("Ele confessou que queria sabotar o show e mostrar que o sucesso de Travis dependia dele.")
                print(f"\nPontuação final: {pontuacao}")
                print("=============================================================================================\n")
                break
            else:
                tentativas -= 1
                pontuacao -= 20
                if tentativas > 0:
                    print("\n================================================================")
                    print(f"❌ Acusação incorreta. Tente novamente! ({tentativas} tentativas restantes)")
                    print("================================================================\n")
                else:
                    print("\n==============================================================")
                    print("❌ Acusação incorreta. Você usou todas as suas chances!")
                    print("O verdadeiro culpado (Leonardo) conseguiu escapar...")
                    print(f"\nPontuação final: {pontuacao}")
                    print("==============================================================\n")
                    break
        else:
            print("\n===========================================")
            print("Esse nome não está entre os suspeitos.")
            print("===========================================\n")

    elif opc == "3":
        if pistas_descobertas:
            print("\n================================================================================")
            print("📜 Pistas já descobertas:")
            for i, pista in enumerate(pistas_descobertas, start=1):
                print(f"{i}) {pista}")
            print("================================================================================\n")
        else:
            print("\n========================================")
            print("Você ainda não descobriu nenhuma pista.")
            print("========================================\n")

    elif opc == "4":
        print("\n==========================================================================")
        print("Você decidiu encerrar a investigação. O caso permanece um mistério...")
        print("==========================================================================\n")
        break

    else:
        print("\n=====================================")
        print("Opção inválida, tente novamente.")
        print("=====================================\n")

print("\n Fim do jogo. Obrigado por jogar O Desaparecimento de Travis Scott!")
