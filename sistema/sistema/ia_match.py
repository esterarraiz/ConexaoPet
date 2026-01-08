from typing import List, Dict

def calcular_compatibilidade(perfil: Dict, pets: List[Dict]) -> List[Dict]:
    resultado = []

    # Normaliza dados do perfil para evitar repetições de .lower()
    especie_preferida = perfil.get("especie_preferida", "").casefold()
    cidade_perfil = perfil.get("cidade", "").casefold()
    estado_perfil = perfil.get("estado", "").casefold()
    tipo_moradia = perfil.get("tipo_moradia", "").casefold()
    tem_quintal = perfil.get("tem_quintal", False)
    energia = perfil.get("energia", "").casefold()
    criancas = perfil.get("criancas", False)
    presenca_pessoas = perfil.get("presenca_pessoas", "").casefold()

    for pet in pets:
        score = 0
        total_pontos = 0

        caracteristicas = (pet.get("caracteristicas") or "").casefold()
        # transformar em set para pesquisas rápidas e evitar substring matches errados
        caracs = set(caracteristicas.split())  
        porte = pet.get("porte", "").casefold()
        especie = pet.get("especie", "").casefold()
        idade = pet.get("idade") or 0
        cidade = pet.get("cidade", "").casefold()
        estado = pet.get("estado", "").casefold()
        castrado = pet.get("castrado", False)

        # --- Filtros excludentes ---
        if especie_preferida != "indiferente" and especie != especie_preferida:
            continue

        if cidade != cidade_perfil or estado != estado_perfil:
            continue

        # --- Regras de pontuação ---
        # 1. Tipo de moradia
        moradia_max = 8 if tipo_moradia == "apartamento" else 3
        moradia_score = 0
        if tipo_moradia == "apartamento":
            if porte in {"pequeno", "médio"}: moradia_score += 3
            if especie == "gato": moradia_score += 2
            if "tranquilo" in caracs: moradia_score += 3
        else:
            if porte in {"médio", "grande"}: moradia_score += 2
            if "protetor" in caracs: moradia_score += 1

        score += moradia_score
        total_pontos += moradia_max

        # 2. Quintal
        quintal_max = 5
        quintal_score = 0
        if tem_quintal:
            if "ativo" in caracs: quintal_score += 3
            if porte in {"médio", "grande"}: quintal_score += 2
        else:
            if "tranquilo" in caracs: quintal_score += 3
            if porte == "pequeno": quintal_score += 2

        score += quintal_score
        total_pontos += quintal_max

        # 3. Energia da pessoa
        energia_max = 6 if energia == "calmo" else 7
        energia_score = 0
        if energia == "calmo":
            if "tranquilo" in caracs: energia_score += 5
            if idade > 5: energia_score += 1
        else:
            if "ativo" in caracs: energia_score += 4
            if "sociável" in caracs: energia_score += 2
            if idade < 5: energia_score += 1

        score += energia_score
        total_pontos += energia_max

        # 4. Crianças
        criancas_max = 10 if criancas else 6
        criancas_score = 0
        if criancas:
            if "sociável" in caracs: criancas_score += 3
            if especie == "cachorro": criancas_score += 3
            if porte in {"pequeno", "médio"}: criancas_score += 2
            if idade < 5: criancas_score += 2
        else:
            if "tranquilo" in caracs: criancas_score += 3
            if especie == "gato": criancas_score += 3

        score += criancas_score
        total_pontos += criancas_max

        # 5. Presença de pessoas
        presenca_max = 7 if presenca_pessoas == "sozinho" else 4
        presenca_score = 0
        if presenca_pessoas == "sozinho":
            if "independente" in caracs: presenca_score += 4
            if especie == "gato": presenca_score += 2
            if castrado == True: presenca_score += 1
            if idade > 1: presenca_score += 1
        else:
            if "sociável" in caracs: presenca_score += 2
            if "ativo" in caracs: presenca_score += 2

        score += presenca_score
        total_pontos += presenca_max

        compatibilidade = int((score / total_pontos) * 100) if total_pontos else 0
        pet["compatibilidade"] = compatibilidade
        resultado.append(pet)

    return sorted(resultado, key=lambda x: x["compatibilidade"], reverse=True)
