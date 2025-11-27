def conversor_temperatura(celsius):

    return (celsius * 9/5) + 32

def calcular_juros(valor, taxa, meses):

    return valor * (1 + taxa * meses)

def agenda(nome, telefone):

    return f"Contato: {nome} - {telefone}"

def calorias_por_refeicao(prato, quantidade):
  
    calorias_base = {
        "salada": 150,
        "arroz": 200,
        "frango_grelhado": 250,
        "pizza": 350
    }
    prato_limpo = prato.lower().replace(" ", "_")
    calorias_por_porcao = calorias_base.get(prato_limpo, 0)
    
    return calorias_por_porcao * quantidade

def tempo_playlist(musicas):
  
    return sum(musicas)



print(f"1. 20°C -> {conversor_temperatura(20):.2f}°F")
print(f"2. Juros R$ 500 a 1% por 2 meses: R$ {calcular_juros(500, 0.01, 2):.2f}")
print(f"3. Agenda: {agenda('Carlos', '12345-6789')}")
print(f"4. Calorias (2 porções de pizza): {calorias_por_refeicao('pizza', 2):.1f}")
print(f"5. Tempo Playlist: {tempo_playlist([3.5, 4.0, 2.5]):.2f} minutos")