import random

print ("JOGO DA TABUADA")

def menu():
    print ('1- Começar')
    print('2- Regras')
    print('3- Sobre o jogo')

def sua_escolha():    
    menu()
    escolha = input ("Escolha uma opção: ")

    match escolha:
        case"1": 
            jogo_da_tabuada()

        case "2": 
            print("REGRAS:" \
            "No momento, este jogo não tem regras, apenas estude.")
        case "3":
            print("O objetivo deste jogo é auxiliar no aprendizado da tabuada e estimular o raciocínio lógico em jogadores de todas as idades")


def jogo_da_tabuada():
    print("SEJA BEM VINDO AO JOGO DA TABUADA")

    sorteio_tabuada = random.randint(2,9) #randow.randint é uma função da biblioteca random para chamar um numero INTeiro aleatorio
    multiplicador = random.randint(1,10)
    numero_escolhido = sorteio_tabuada * multiplicador

    print(f"O número sorteado foi: {numero_escolhido}")

    while True:
        try:
            chute_tabuada = int(input(f"O número {numero_escolhido} pertence a qual tabuada (do 1 ao 9): "))

            if numero_escolhido % chute_tabuada == 0:
                print(f"Parabéns, você acertou, o {numero_escolhido}")      
                break

            else:
                print("Você errou, tente novamente.") 
        except ValueError:
            print("Erro! Digite apenas números inteiros (ex: 2, 5, 9).")

    print(f"Agora tente acertar qual a multiplicação da tabuada do {chute_tabuada} resulta em {numero_escolhido}")
    while True:
        try:
            fator = int(input(f"{chute_tabuada} X ?: "))  
            if chute_tabuada * fator == numero_escolhido: 
                print("Parabéns, você sabe tudo sobre tabuada!")   
                break
            else:
                print("Você errou, tente novamente.")
        except ValueError:
            print("Erro! Digite apenas números inteiros (ex: 2, 5, 9).")

sua_escolha()





