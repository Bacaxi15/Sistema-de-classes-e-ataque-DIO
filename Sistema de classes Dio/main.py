print ("Bem-vindo guerreiro(a), escolha sua classe:")

class heroi:

    ATAQUES_POR_TIPO = {
        "mago": "magia",
        "guerreiro": "espada",
        "monge": "artes marciais",
        "ninja": "shuriken",
    }

    def __init__(self, nome: str, idade: int, tipo: str):
        self.nome = nome
        self.idade = idade
        self.tipo = tipo.strip().lower()

    def atacar(self) -> str:
        ataque = self.ATAQUES_POR_TIPO.get(self.tipo, "um ataque básico")
        mensagem = f"o {self.tipo} atacou usando {ataque}"
        print(mensagem)
        return(mensagem)

def criar_heroi_interativo() -> heroi:
    tipos_validos = list (heroi.ATAQUES_POR_TIPO.keys())

    nome = input ("Digite o nome do herói:").strip ()

    while True:
        try:
            idade = int(input("Digite a idade do herói (número inteiro): ").strip())
            if idade <= 0:
                print("A idade deve ser positiva. Tente novamente.")
                continue
            break
        except ValueError:
            print("Valor inválido. Digite um número inteiro para a idade.")

    while True:
        tipo = input(f"Digite o tipo ({','.join(tipos_validos)}): ").strip().lower()
        if tipo in tipos_validos:
            break
        print("Tipo inválido. Tente novamente")

    return heroi(nome, idade, tipo)

def main():
    print("=== Criador de Heróis ===")
    herois_criados = []

    while True:
        heroi = criar_heroi_interativo()
        herois_criados.append(heroi)

        heroi.atacar()

        continuar = input ("Deseja criar outro herói?(s/n): ").strip().lower()
        if continuar !="s":
            break
    
    print("\n=== Resumo dos ataques ===")
    for h in herois_criados:
        h.atacar()

if __name__ == "__main__":
    main()