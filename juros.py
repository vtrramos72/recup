# =================================================================
# CONJUNTO DE 5 FUNÇÕES SOLICITADAS EM UM ÚNICO ARQUIVO
# =================================================================

def conversor_temperatura(celsius):
    """
    1. Converte a temperatura de Celsius para Fahrenheit.
    Fórmula: F = C * (9/5) + 32
    Contexto: Viagem aos EUA, conversão de previsão do tempo.
    """
    return (celsius * 9/5) + 32

# ---

def calcular_juros(valor, taxa, meses):
    """
    2. Calcula o valor final (Montante) de um investimento com juros simples.
    Fórmula: M = P * (1 + i * t)
    A 'taxa' deve ser um decimal (ex: 0.015 para 1.5%).
    Contexto: Saber o valor final de uma aplicação após alguns meses.
    """
    return valor * (1 + taxa * meses)

# ---

def agenda(nome, telefone):
    """
    3. Recebe nome e telefone e retorna uma string de contato formatada.
    Formato: "Contato: Nome - Telefone"
    Contexto: Criação de uma agenda digital simples.
    """
    return f"Contato: {nome} - {telefone}"

# ---

def calorias_por_refeicao(prato, quantidade):
    """
    4. Calcula as calorias totais multiplicando a quantidade pela caloria base do prato.
    Calorias base (fictícias) são usadas para demonstração.
    Contexto: Controle de dieta e cálculo de calorias totais.
    """
    # Dicionário simples de calorias base (fictício)
    calorias_base = {
        "salada": 150,
        "arroz": 200,
        "frango_grelhado": 250,
        "pizza": 350
    }
    prato_limpo = prato.lower().replace(" ", "_")
    calorias_por_porcao = calorias_base.get(prato_limpo, 0)
    
    return calorias_por_porcao * quantidade

# ---

def tempo_playlist(musicas):
    """
    5. Recebe uma lista de durações de músicas (em minutos) e retorna o tempo total.
    Contexto: Saber a duração total de uma playlist.
    """
    # Soma todos os elementos da lista
    return sum(musicas)

# =================================================================
# EXEMPLOS DE USO
# =================================================================

print("--- Testes das 5 Funções ---")

# 1. Conversor de Temperatura
print(f"1. 10°C em Fahrenheit: {conversor_temperatura(10):.2f}°F")

# 2. Cálculo de Juros
print(f"2. Montante de R$ 1000 a 3% por 4 meses: R$ {calcular_juros(1000, 0.03, 4):.2f}")

# 3. Agenda
print(f"3. Contato formatado: {agenda('João', '99999-9999')}")

# 4. Calorias por Refeição
print(f"4. Calorias de 3 porções de 'Arroz': {calorias_por_refeicao('Arroz', 3):.1f}")

# 5. Tempo Playlist
print(f"5. Tempo total de [2.5, 3.5, 4.0] minutos: {tempo_playlist([2.5, 3.5, 4.0]):.2f} minutos")