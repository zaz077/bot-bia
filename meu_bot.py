import telebot
import time
import random
import os

# =========== ÁREA DE CONFIGURAÇÃO (FINAL E CORRETA) ===========
TOKEN = "8427431041:AAGJVosHwijTjlSjXgy6IpU-8kxExxo5_U4" # Token do @biazinhagerentebot
CHAT_ID = "-1002890782741" # ID do grupo "Bia Prévias 🙈"
INTERVALO_ENTRE_POSTS_EM_MINUTOS = 60 # RITMO NORMAL: 1 POST POR HORA

# =========== ARSENAL DE POSTS (MODELO 3 - ATUALIZADO COM BOTÃO DUPLO) ===========
posts = [
    # Post 1
    {"legenda": "O vídeo que meu ex me proibiu de postar.\nAzar o dele, sorte a sua.\nClica embaixo. 👇", "midia": "AgACAgEAAyEFAASo7DjxAANwaLkBFPLLCRqOcOcFvv5-l1DHEwAD_q0xG-AHyUUB-6YHKeQeTgEAAwIAA3kAAzYE", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 2
    {"legenda": "Isso aqui é ilegal em 3 países.\nClica pra descobrir o motivo. 😏👇", "midia": "AgACAgEAAyEFAASo7DjxAANxaLkBFNAj-vCND1N0DT5545dPxLoAAv-tMRvgB8lFEbE2oC2I0YQBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 3
    {"legenda": "Aposto que você não dura 30 segundos assistindo o resto.\nMe prova o contrário. 🔥", "midia": "AgACAgEAAyEFAASo7DjxAANyaLkBFFOrqO_0hNmXx5ELgV76DGUAA64xG-AHyUUy1izxlyl6rgEAAwIAA3kAAzYE", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 4
    {"legenda": "Imagina que essa foto tem som. \nO áudio completo tá te esperando no VIP. \n🤫👇", "midia": "AgACAgEAAyEFAASo7DjxAANzaLkBFIx_Gk-tBhwM3rYH40DIq7EAAg2uMRvgB8lF43yE__9cWSYBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 5
    {"legenda": "98% dos caras não têm coragem de ver o final desse vídeo. \nE você? Clica aí. 👇", "midia": "AgACAgEAAyEFAASo7DjxAAN0aLkBFCuvCGnfGAsfo5MXuKqAOd8AAg-uMRvgB8lFFuqQKiWTQqcBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 6
    {"legenda": "Sem filtro, sem roteiro, só eu e a câmera. \nO resultado completo tá no botão. 😈", "midia": "AgACAgEAAyEFAASo7DjxAAN1aLkBFOjeQdZfqPFxyQ25XVR0sIkAAhGuMRvgB8lF0QtMFtVU5SgBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 7
    {"legenda": "Um gostinho do que acontece quando eu acho que ninguém tá olhando... \nO resto é proibido. 👇", "midia": "AgACAgEAAyEFAASo7DjxAAN2aLkBFBbW9_zJPNUzeLe0QvByRcwAAhKuMRvgB8lFUgHy6cDsYIIBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 8
    {"legenda": "Isso é um convite. \nOnde a gente vai terminar a noite depende do seu clique. \n🔥👇", "midia": "AgACAgEAAyEFAASo7DjxAAN3aLkBFJt1iOLWcLorJVwZHb6vt38AAhSuMRvgB8lFpWzm-EhCC-MBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 9
    {"legenda": "Me pediram pra não postar isso. \nTarde demais. \nClica antes que eu me arrependa. 💣", "midia": "AgACAgEAAyEFAASo7DjxAAN4aLkBFLQvrPvzDqNr2O96A1z3gD0AAhWuMRvgB8lFoRRLjQyTqEIBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 10
    {"legenda": "Se essa foto te incomodou, nem sonhe em clicar no botão. \n🔞👇", "midia": "AgACAgEAAyEFAASo7DjxAAN5aLkBFPyFOpWR3lpVQAkIS0TwxuIAAheuMRvgB8lFPRgpOGldrGMBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 11
    {"legenda": "Minha DM lotou depois que postei isso nos stories por 5 minutos. \nAgora tá aqui pra sempre. \n👇", "midia": "AgACAgEAAyEFAASo7DjxAAN6aLkBFapLQMpz6UdlrrTKOUcONUoAAhiuMRvgB8lFDNtHcG8BAiQBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 12
    {"legenda": "O que acontece nos bastidores, geralmente fica nos bastidores. \nHoje não. 🔥", "midia": "AgACAgEAAyEFAASo7DjxAAN7aLkBFS1IUC0CGp4NyMyG-JKZjaAAAhmuMRvgB8lFuL3uzWEtgPQBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 13
    {"legenda": "Tô te esperando no VIP pra gente terminar o que essa foto começou. \n😏👇", "midia": "AgACAgEAAyEFAASo7DjxAAN5aLkBFPyFOpWR3lpVQAkIS0TwxuIAAheuMRvgB8lFPRgpOGldrGMBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 14
    {"legenda": "Alerta: o conteúdo no botão abaixo vicia. \nNão diga que não avisei. \n😈👇", "midia": "AgACAgEAAyEFAASo7DjxAAN9aLkBFa41dlfLeHOVO_NY6zmdIc0AAh2uMRvgB8lFacZSNyvnphcBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 15
    {"legenda": "A diferença entre a prévia e o vídeo completo é a mesma entre um beijo e uma foda. \nClica pra entender. 💦", "midia": "AgACAgEAAyEFAASo7DjxAAN-aLkBFQwkn5eW5OOIphUbpwM_m2kAAhyuMRvgB8lFWei28JXI7UEBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 16
    {"legenda": "Mandei isso pro cara errado sem querer. \nAgora vou mandar pra pessoa certa: você. \n👇", "midia": "AgACAgEAAyEFAASo7DjxAAN_aLkBFcWVjCulwpGs8RIoR01UNBIAAh6uMRvgB8lFqDXv0UP2PyUBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 17
    {"legenda": "A definição de 'proibido para menores'. \nSe você for maior, o botão é todo seu. \n🔞👇", "midia": "AgACAgEAAyEFAASo7DjxAAOAaLkBFeBzUWAq0q5zcdLwsQhaYQsAAiCuMRvgB8lF2_1Nm9di9k0BAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 18
    {"legenda": "Tem coisas que eu só faço pra quem paga. \nIsso é uma delas. 🔥", "midia": "AgACAgEAAyEFAASo7DjxAAOBaLkBFTbO6yOnEw00-LP8d72-Lw8AAiGuMRvgB8lFkcg4_lf772gBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 19
    {"legenda": "Um segredo entre eu, você e quem mais tiver coragem de clicar. \n🤫👇", "midia": "AgACAgEAAyEFAASo7DjxAAOCaLkBFS3Oi8Uvt78afH4onaaCb5IAAh-uMRvgB8lFye3v5bwat78BAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 20
    {"legenda": "Pensa no seu desejo mais sujo. \nProvavelmente tá no vídeo que esse botão abre. 😈👇", "midia": "AgACAgEAAyEFAASo7DjxAAODaLkBFRvT1Eb5YuFdS5ToEBESA3AAAiKuMRvgB8lFNI62I89UBTMBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 21
    {"legenda": "Eu ia descrever o que acontece, \nmas é melhor você ver com os próprios olhos. 💦", "midia": "AgACAgEAAyEFAASo7DjxAAOEaLkBFcvFaxxtWN3XpKig2dj0O3EAAiOuMRvgB8lF3051vTlzPgkBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 22
    {"legenda": "Isso não é um teste. \nÉ uma armadilha de gemidos. \nClica por sua conta e risco. 💣👇", "midia": "AgACAgEAAyEFAASo7DjxAAOFaLkBFbsnGkHXXNuVR_4UTthNRL8AAiauMRvgB8lFZih0zmi_yK0BAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 23
    {"legenda": "A versão sem censura que nenhuma plataforma deixaria no ar. \nSó no meu VIP. 👇", "midia": "AgACAgEAAyEFAASo7DjxAAOGaLkBFf8trH-raAFAS2GJYUeXRMgAAiSuMRvgB8lFolyUX0BctnABAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
    # Post 24
    {"legenda": "Se você acha que já viu de tudo, clica no botão e repense suas certezas. \n🔥", "midia": "AgACAgEAAyEFAASo7DjxAAOHaLkBFYhBGVn4Gmz_RgnskVtxaGMAAiWuMRvgB8lFxkX8cUygfSgBAAMCAAN5AAM2BA", "texto_botao_1": "🔥 MEU VIP 🔥", "link_botao_1": "https://t.me/BIA_ROSINHAbot", "texto_botao_2": "📲 Comprar meu WhatsApp 📲", "link_botao_2": "https://t.me/MeuWhastAppbot"},
]

# Daqui pra baixo, o motor da máquina.
# ---------------------------------------------------------------------
# Verifica se o token foi carregado do servidor (para deploy online)
if TOKEN is None and "BOT_TOKEN" in os.environ:
    TOKEN = os.environ["BOT_TOKEN"]

if TOKEN is None:
    print("ERRO CRÍTICO: Token não encontrado. Defina a variável TOKEN ou a variável de ambiente BOT_TOKEN.")
    exit()

bot = telebot.TeleBot(TOKEN)
print(">>> BOT COM FUNIL DUPLO INICIADO. Operação em máxima potência. <<<")

while True:
    try:
        post_aleatorio = random.choice(posts)
        markup = telebot.types.InlineKeyboardMarkup()

        # Criando os dois botões a partir das informações do post
        btn1 = telebot.types.InlineKeyboardButton(text=post_aleatorio["texto_botao_1"], url=post_aleatorio["link_botao_1"])
        btn2 = telebot.types.InlineKeyboardButton(text=post_aleatorio["texto_botao_2"], url=post_aleatorio["link_botao_2"])

        # Adicionando os dois botões na mesma linha, lado a lado
        markup.add(btn1, btn2)
        
        bot.send_photo(CHAT_ID, photo=post_aleatorio['midia'], caption=post_aleatorio['legenda'], reply_markup=markup)
        print(f"Post com botão duplo enviado: {post_aleatorio['legenda']}")
        
        print(f"Próximo post em {INTERVALO_ENTRE_POSTS_EM_MINUTOS} minutos...")
        time.sleep(INTERVALO_ENTRE_POSTS_EM_MINUTOS * 60)
        
    except Exception as e:
        print(f"Ocorreu um erro: {e}. Verificando o file_id: {post_aleatorio.get('midia', 'N/A')}")
        time.sleep(30)