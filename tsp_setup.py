# --- Matriz de Distâncias (Instância USA13) ---
# 0: New York, 1: Los Angeles, 2: Chicago, 3: Minneapolis, 4: Denver,
# 5: Dallas, 6: Seattle, 7: Boston, 8: San Francisco, 9: St. Louis,
# 10: Houston, 11: Phoenix, 12: Salt Lake City
USA13 = [
    [0, 2451, 713, 1018, 1631, 1374, 2408, 213, 2571, 875, 1420, 2145, 1972],
    [2451, 0, 1745, 1524, 831, 1240, 959, 2596, 403, 1589, 1374, 357, 579],
    [713, 1745, 0, 355, 920, 803, 1737, 851, 1858, 262, 940, 1453, 1260],
    [1018, 1524, 355, 0, 700, 862, 1395, 1123, 1584, 466, 1056, 1280, 987],
    [1631, 831, 920, 700, 0, 663, 1021, 1769, 949, 796, 879, 586, 371],
    [1374, 1240, 803, 862, 663, 0, 1681, 1551, 1765, 547, 225, 887, 999],
    [2408, 959, 1737, 1395, 1021, 1681, 0, 2493, 678, 1724, 1891, 1114, 701],
    [213, 2596, 851, 1123, 1769, 1551, 2493, 0, 2699, 1038, 1605, 2300, 2099],
    [2571, 403, 1858, 1584, 949, 1765, 678, 2699, 0, 1744, 1645, 653, 600],
    [875, 1589, 262, 466, 796, 547, 1724, 1038, 1744, 0, 679, 1272, 1162],
    [1420, 1374, 940, 1056, 879, 225, 1891, 1605, 1645, 679, 0, 1017, 1200],
    [2145, 357, 1453, 1280, 586, 887, 1114, 2300, 653, 1272, 1017, 0, 504],
    [1972, 579, 1260, 987, 371, 999, 701, 2099, 600, 1162, 1200, 504, 0],
]

def eh_valida_rota(rota):
    """
    Verifica se a rota é válida (contém 13 cidades únicas, de 0 a 12).
    """
    num_cidades = len(USA13) # 13
    
    if len(rota) != num_cidades:
        return False
        
    # Verifica por duplicatas (estilo de loop similar ao do exemplo)
    for i in range(num_cidades):
        # Garante que a cidade está no range (0-12)
        if rota[i] < 0 or rota[i] >= num_cidades:
            return False
        
        # Compara com as cidades subsequentes
        for j in range(i + 1, num_cidades):
            if rota[i] == rota[j]:
                return False # Encontrou uma duplicata
    
    # Se passou por tudo, a rota é válida
    return True

def Distancia_total(rota):
    """
    Calcula a distância total de uma rota, incluindo o retorno à origem.
    A rota deve ser uma permutação de 13 elementos [0...12].
    """
    # Adiciona a verificação de validade (como no exemplo)
    if not eh_valida_rota(rota):
        return 0 # Retorna 0 se a rota for inválida

    total = 0
    num_cidades = len(rota) # 13
    
    # Loop para somar a distância entre as cidades
    for posicao in range(num_cidades - 1):
        cidade_atual = rota[posicao]
        prox_cidade = rota[posicao + 1]
        total += USA13[cidade_atual][prox_cidade]
        
    # Adiciona a distância da última cidade de volta para a primeira
    cidade_ultima = rota[-1]    # Pega o último item da rota (ex: 3)
    cidade_primeira = rota[0] # Pega o primeiro item da rota (ex: 0)
    total += USA13[cidade_ultima][cidade_primeira]
    
    return total

# --- Seção de Testes ---
if __name__ == "__main__":
    
    print("--- TESTES DE VALIDAÇÃO ---")
    
    rota_valida = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    rota_invalida_curta = [0, 1, 2]
    rota_invalida_repetida = [0, 1, 2, 3, 4, 5, 5, 7, 8, 9, 10, 11, 12]
    
    print(f"Rota [0..12] é válida? {eh_valida_rota(rota_valida)}")
    print(f"Rota [0,1,2] é válida? {eh_valida_rota(rota_invalida_curta)}")
    print(f"Rota [..5,5..] é válida? {eh_valida_rota(rota_invalida_repetida)}")
    
    print("\n\n--- TESTES DE DISTÂNCIA (FITNESS) ---")
    
    # Rota Sequencial (0 -> 1 -> ... -> 12 -> 0)
    dist_sequencial = Distancia_total(rota_valida)
    print(f"Rota Sequencial [0..12]: {dist_sequencial} milhas")
    
    # Rota do exemplo (convertida para 13 elementos)
    # Rota do professor: [0, 4, 5, 8, 11, 10, 9, 2, 7, 6, 1, 12, 3, 0]
    # Nossa rota (sem o 0 no final): [0, 4, 5, 8, 11, 10, 9, 2, 7, 6, 1, 12, 3]
    rota_exemplo = [0, 4, 5, 8, 11, 10, 9, 2, 7, 6, 1, 12, 3]
    dist_exemplo = Distancia_total(rota_exemplo)
    print(f"Rota Exemplo [0,4..3]: {dist_exemplo} milhas") 
