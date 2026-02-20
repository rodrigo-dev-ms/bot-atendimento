from fastapi import FastAPI
from datetime import datetime, time

app = FastAPI()

# -----------------------------------
# configurações de horário
# -----------------------------------

HORARIO_SEG_SEX_INICIO = time(7, 0)     # 07:00
HORARIO_SEG_SEX_FIM = time(20, 0)       # 20:00

HORARIO_SAB_INICIO = time(8, 0)         # 08:00
HORARIO_SAB_FIM = time(12, 0)           # 12:00

def dentro_do_horario():
    agora = datetime.now()
    hora_atual = agora.time()
    dia_semana = agora.weekday()
    """
    weekday():
    0 = segunda
    1 = terça
    2 = quarta
    3 = quinta
    4 = sexta
    5 = sábado
    6 = domingo
    """

    # Segunda a sexta
    if 0 <= dia_semana <= 4:
        return HORARIO_SEG_SEX_INICIO <= hora_atual <= HORARIO_SEG_SEX_FIM

    # Sábado
    if dia_semana == 5:
        return HORARIO_SAB_INICIO <= hora_atual <= HORARIO_SAB_FIM

    # Domingo
    return False


# -----------------------------------
# endpoint de saúde
# -----------------------------------

@app.get("/")
def root():
    return {"status": "bot ativo"}


# ------------------------------------
# Webhook (simulação Whatsapp)
# ------------------------------------

@app.post("/webhook")
def webhook(payload: dict):
    """

    payload simula a mensagem recebida do cliente
    Exemplo:
    {
        "from": "Cliente",
        "message": "olá"
        }
    """

    mensagem = payload.get("message", "").lower().strip()

    if dentro_do_horario():

        if mensagem in ["", "oi", "oii", "opa", "olá", "ola", "bom dia", "boa tarde", "boa noite", "qual o valor"]:
            resposta = (
                "Olá! 😊\n"
                "Aqui é a *Leydiane*, da *R&L Móveis*.\n\n"
                "Como posso te ajudar?\n"
                "1️⃣ Me envie o catálogo\n"
                "2️⃣ Informações sobre entrega\n"
                "3️⃣ Falar com a vendedora"
            )

        elif "1" in mensagem or "catálogo" in mensagem or "catalogo" in mensagem:
            resposta = (
                "Perfeito! 📘\n\n"
                "Vou te enviar nosso catálogo em instantes. Me informe os produtos que busca.\n"
                "Se precisar de ajuda para escolher, é só me chamar 😊"
            )

        elif "2" in mensagem or "entrega" in mensagem:
            resposta = (
                "Certo! 🚚\n\n"
                "Trabalhamos com entrega e montagem no mesmo dia, sem taxa, para toda a região metropolitana.\n"
                "O prazo varia conforme o horário e endereço.\n\n"
                "Se quiser, me diga seu bairro ou cidade, ou aguarde."
            )

        elif "3" in mensagem or "vendedora" in mensagem:
            resposta = (
                "Perfeito! 👩‍💼\n\n"
                "Assim que possível já lhe atenderei.\n"
                "Só um momento, por favor. 🙏"
            )

        else:
            resposta = (
                "Desculpe, não consegui entender sua mensagem. 🤔\n\n"
                "Por favor, escolha uma das opções abaixo:\n"
                "1️⃣ Me envie o catálogo\n"
                "2️⃣ Informações sobre entrega\n"
                "3️⃣ Falar com a vendedora"
            )

    else:
        resposta = (
            "Olá! 👋\n"
            "No momento estamos fora do nosso horário de atendimento.\n\n"
            "🕘 Atendimento:\n"
            "• Segunda a sexta: 07h às 20h\n"
            "• Sábado: 08h às 12h\n\n"
            "Por favor, deixe uma mensagem curta com o que você precisa "
            "que retornarei assim que possível. 🙏"
        )

    return {"reply": resposta}