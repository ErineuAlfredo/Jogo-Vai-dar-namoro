import time
import os
import sys

# Função para limpar a tela
def limpar():
    os.system("cls" if os.name == "nt" else "clear")

# Função para imprimir com efeito de digitação dramática
def digitar(texto, delay=0.03):
    for letra in texto:
        print(letra, end="", flush=True)
        time.sleep(delay)
    print()

# Cores ANSI
RESET = "\033[0m"
VERMELHO = "\033[91m"
VERDE = "\033[92m"
AMARELO = "\033[93m"
AZUL = "\033[94m"
ROSA = "\033[95m"
CINZA = "\033[90m"

# ASCII ART título
titulo = f"""
{ROSA}
██╗   ██╗ █████╗ ██╗    ██████╗  █████╗ ██████╗     ███╗   ██╗ █████╗ ███╗   ███╗
██║   ██║██╔══██╗██║    ██╔══██╗██╔══██╗██╔══██╗    ████╗  ██║██╔══██╗████╗ ████║
██║   ██║███████║██║    ██████╔╝███████║██║  ██║    ██╔██╗ ██║███████║██╔████╔██║
╚██╗ ██╔╝██╔══██║██║    ██╔═══╝ ██╔══██║██║  ██║    ██║╚██╗██║██╔══██║██║╚██╔╝██║
 ╚████╔╝ ██║  ██║██║    ██║     ██║  ██║██████╔╝    ██║ ╚████║██║  ██║██║ ╚═╝ ██║
  ╚═══╝  ╚═╝  ╚═╝╚═╝    ╚═╝     ╚═╝  ╚═╝╚═════╝     ╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝     ╚═╝
{RESET}
"""

# Lista completa de questões
questoes = [
    "0 – Eu te amo, quero namorar contigo ❤️💍",
    "1 – Quero sair contigo num encontro 🍷🌹",
    "2 – Já pensei em ti antes de dormir 😴💭",
    "3 – A primeira coisa que me atrai em ti é única ✨😍",
    "4 – Adoro quando posso abraçar-te ou segurar tua mão 🤗💞",
    "5 – Sei o lugar perfeito para passarmos um dia juntos 🏖️🌅",
    "6 – Fico feliz quando recebo mensagem tua 📩😊",
    "7 – Acho que combinamos como casal 💑💖",
    "8 – Tenho uma lembrança linda contigo 📸💘",
    "9 – Gosto muito da tua voz 🎤💗",
    "10 – Beijaria-te em público sem hesitar 😘💋",
    "11 – Já pensei em te dar um beijo 💏❤️",
    "12 – Já fiquei pensando em ti 🤔💕",
    "13 – Tenho um momento favorito contigo 🌟💖",
    "14 – Sei exatamente onde te daria o primeiro beijo 😏💋",
    "15 – Tenho vontade de passar uma noite inteira conversando contigo 🌙🛋️",
    "16 – Já sorri sozinho(a) lembrando de ti 😊💭",
    "17 – Sinto que temos química 🔥💓",
    "18 – Lembro da coisa mais fofa que já fiz por ti 🥰🎁",
    "19 – Já imaginei como seria um encontro perfeito nosso 🌹🍽️",
    "20 – Sei o que mais gosto quando estamos juntos ❤️🤗",
    "21 – Já imaginei algo picante contigo 🔥😉",
    "22 – A parte do teu corpo que mais me chama atenção é especial 👀💖",
    "23 – Quero te beijar agora 💋😍",
    "24 – Tenho curiosidade de sentir teu cheiro de perto 👃🌸",
    "25 – Prefiro beijo lento ou intenso contigo, depende do momento 💏🔥",
    "26 – Tocaria no teu corpo se estivéssemos sozinhos ✋😉",
    "27 – Já sonhei contigo de forma quente 😴🔥",
    "28 – Adoro quando me provocas 😏💞",
    "29 – Aceitaria dormir contigo hoje 🛏️❤️",
    "30 – Acho que seríamos bons juntos na cama 🔥😌",
    "31 – Já fiquei excitado(a) só de pensar em ti 😳💓",
    "32 – Quero explorar teu corpo 👐🔥",
    "33 – Sei exatamente onde te beijaria primeiro 😏💋",
    "34 – Faria carinho em ti até adormeceres 🤗🌙",
    "35 – Já pensei em te ver sem roupa 👀🔥",
    "36 – Adoro a ideia de estarmos abraçados na cama 🛏️🤗",
    "37 – Tenho uma fantasia contigo 🌀😉",
    "38 – Teria coragem de te seduzir 😏🔥",
    "39 – Acho que beijas bem 😘💓",
    "40 – Sei onde gostaria que me tocasses ✋💞",
    "41 – Qual é a tua comida preferida? 🍝🍕",
    "42 – Gostas mais de praia ou montanha? 🏖️🏔️",
    "43 – Qual foi o último filme que viste? 🎬🍿",
    "44 – Qual é a tua cor favorita? 🎨💙",
    "45 – Tens algum animal de estimação? 🐶🐱",
    "46 – Preferes frio ou calor? ❄️☀️",
    "47 – Qual país gostarias de visitar? 🌍🛫",
    "48 – Gostas de cozinhar? 🍳🥗",
    "49 – Qual é o teu hobby favorito? 🎯🎸",
    "50 – Já viajaste para fora da tua cidade? 🚗🗺️",
    "51 – Envia um áudio dizendo “quero-te” para mim 🎙️❤️",
    "52 – Manda um emoji que descreve como me vês 😏💬",
    "53 – Coloca uma frase sobre mim no teu status por 1 hora 📝💘",
    "54 – Manda uma selfie sorrindo para mim 🤳😊",
    "55 – Manda uma música que te faça pensar em mim 🎶💓",
    "56 – Escreve “meu nome❤️” num papel e manda foto 📝📸",
    "57 – Manda um áudio de 5 segundos chamando meu nome 🎤💖",
    "58 – Manda um olhar sedutor na próxima foto que enviares 😉📷",
    "59 – Responde apenas com emojis por 3 mensagens seguidas 😏💬",
    "60 – Descreve-me em 3 palavras 📝❤️",
    "61 – Manda um “bom dia” criativo para mim amanhã 🌞💌",
    "62 – Escolhe um apelido para mim agora 🐻❤️",
    "63 – Manda um áudio dizendo algo romântico 🎙️💖",
    "64 – Manda uma frase misteriosa sobre nós 🌙💬",
    "65 – Manda uma foto com a tua melhor pose 📸😉",
    "66 – Responde rápido: beijo ou abraço meu? 😘🤗",
    "67 – Fala a minha qualidade que mais gostas 💡💞",
    "68 – Manda uma frase que me deixaria curioso 🤔💭",
    "69 – Escreve algo picante e manda sem explicar 🔥💬",
    "70 – Envia um gif romântico para mim 🎞️💓",
    "71 – O que farias comigo se estivéssemos sozinhos no quarto? 🛏️😉",
    "72 – O que farias comigo se eu te abraçasse por trás? 🤗🔥",
    "73 – O que farias comigo se eu te desse um beijo no pescoço? 💋😏",
    "74 – O que farias comigo se eu te chamasse para dormir na minha casa? 🏠💓",
    "75 – O que farias comigo se eu dissesse “estou com saudade”? 💌🥺",
    "76 – O que farias comigo se estivéssemos na praia à noite? 🌊🌙",
    "77 – O que farias comigo se eu te olhasse fixamente nos olhos? 👀❤️",
    "78 – O que farias comigo se eu segurasse a tua mão? 🤝💘",
    "79 – O que farias comigo se te puxasse para perto? 😏💞",
    "80 – O que farias comigo se estivéssemos num sofá juntos? 🛋️💓",
    "81 – O que farias comigo se eu te chamasse para ver um filme? 🎬🍫",
    "82 – O que farias comigo se estivéssemos dançando juntos? 💃🕺",
    "83 – O que farias comigo se eu te dissesse “hoje és só meu/minha”? ❤️🔥",
    "84 – O que farias comigo se eu te desse um beijo demorado? 💋💓",
    "85 – O que farias comigo se eu cochichasse no teu ouvido? 👂😏",
    "86 – O que farias comigo se eu te dissesse “vem cá”? 👉💖",
    "87 – O que farias comigo se estivéssemos numa noite de chuva? 🌧️❤️",
    "88 – O que farias comigo se eu encostasse minha testa na tua? 🤞💞",
    "89 – O que farias comigo se eu te chamasse para um banho de piscina à noite? 🏊‍♀️🌙",
    "90 – O que farias comigo se eu te convidasse para um fim de semana só nós dois? 🏡❤️",
    "91 – Quero-te de um jeito que não sei explicar ❤️💫",
    "92 – Tu és especial para mim 💝✨",
    "93 – Sinto-me bem contigo 😊💖",
    "94 – Amo a forma como me olhas 😍👀",
    "95 – Penso em ti todos os dias 🥰💭",
    "96 – Quero estar ao teu lado 🤝❤️",
    "97 – És incrível 🌟💘",
    "98 – Adoro a nossa conexão 🔗💓",
    "99 – Sempre fico feliz quando falamos 📱😊",
    "100 – Não consigo imaginar não falar contigo 💬💔",
    "101 – És diferente de qualquer pessoa que já conheci 🦋💖",
    "102 – Fazes-me sorrir sem esforço 😊💘",
    "103 – Amo ouvir a tua voz 🎧💗",
    "104 – Gosto de ti mais do que pensas 💝😉",
    "105 – Quero conhecer cada detalhe teu 📖💓",
    "106 – És uma tentação para mim 😏🔥",
    "107 – Gosto da tua energia ⚡💖",
    "108 – Tu és meu ponto fraco ❤️💢",
    "109 – És exatamente o que eu procurava 💘💎",
    "110 – Estou feliz por ter-te na minha vida 🌈❤️"
]

# Início do jogo
try:
    limpar()
    print(titulo)
    digitar(f"{AMARELO}🔥 Bem-vindo(a) ao Jogo Mais Envolvente da Sua Vida! 🔥{RESET}", 0.02)
    digitar(f"{CINZA}📜 Regras simples, mas atenção: existe um número proibido...{RESET}", 0.03)
    digitar(f"{VERMELHO}❗ Se alguém escolher o número 200... o jogo acaba IMEDIATAMENTE.{RESET}", 0.04)
    digitar(f"{CINZA}Alguns dizem que é apenas superstição... outros dizem que é uma maldição.{RESET}", 0.03)
    print()
    time.sleep(1)

    idade = int(input(f"{VERMELHO}Digite sua idade: {RESET}"))
    if idade < 18:
        digitar(f"{VERMELHO}Idade insuficiente para participar. Volte quando for mais experiente...{RESET}")
        sys.exit()

    digitar(f"{VERDE}Perfeito! Vamos começar... mas cuidado com suas escolhas.{RESET}")
    time.sleep(1)

    menina = input(f"{ROSA}Digite o nome da jogadora: {RESET}")
    rapaz = input(f"{AZUL}Digite o nome do jogador: {RESET}")

    digitar(f"{AMARELO}📜 Regras:{RESET} Escolham números de 0 a {len(questoes)-1}.", 0.02)
    digitar("O outro jogador deverá responder ou realizar o desafio correspondente.", 0.02)
    digitar(f"{CINZA}Mas lembrem-se: o número 200 não está na lista... e não deve ser escolhido.{RESET}", 0.03)
    time.sleep(1)

    digitar(f"{VERDE}Que comecem os jogos! 🎭{RESET}")
    time.sleep(1)

    while True:
        print()
        try:
            escolha_menina = int(input(f"{ROSA}{menina}{RESET}, escolha um número: "))
            if escolha_menina == 200:
                digitar(f"{VERMELHO}⚠ Número proibido! O jogo termina aqui...{RESET}", 0.05)
                sys.exit()
            if 0 <= escolha_menina < len(questoes):
                print(f"{VERDE}Desafio:{RESET} {questoes[escolha_menina]}")
            else:
                print(f"{VERMELHO}Número inválido! Escolha entre 0 e {len(questoes)-1}.{RESET}")
                continue

            escolha_rapaz = int(input(f"{AZUL}{rapaz}{RESET}, escolha um número: "))
            if escolha_rapaz == 200:
                digitar(f"{VERMELHO}⚠ Número proibido! O jogo termina aqui...{RESET}", 0.05)
                sys.exit()
            if 0 <= escolha_rapaz < len(questoes):
                print(f"{VERDE}Desafio:{RESET} {questoes[escolha_rapaz]}")
            else:
                print(f"{VERMELHO}Número inválido! Escolha entre 0 e {len(questoes)-1}.{RESET}")

        except ValueError:
            print(f"{VERMELHO}Por favor, digite apenas números.{RESET}")

except Exception as e:
    print(f"{VERMELHO}Ocorreu um erro: {e}{RESET}")