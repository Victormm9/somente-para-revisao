#aqui vou desenvolver meu codigo de teste para a revisão
# Lista (array) principal que armazenará os dicionários de cada motor
motores = []
proximo_id = 1


def cadastrar_motor():
    global proximo_id
    print("\n--- NOVO CADASTRO DE MOTOR ---")

    modelo = input("Modelo/Série: ").strip()
    fabricante = input("Fabricante: ").strip()

    try:
        potencia = float(input("Potência (cv): "))
        rotacao = int(input("Rotação nominal (RPM): "))
        tensao = input("Tensão (ex: 220/380V): ").strip()
    except ValueError:
        print(
            "\n[Erro] Potência e Rotação devem ser valores numéricos. Cadastro cancelado."
        )
        return

    motor = {
        "id": proximo_id,
        "modelo": modelo,
        "fabricante": fabricante,
        "potencia_cv": potencia,
        "rotacao_rpm": rotacao,
        "tensao": tensao,
    }

    motores.append(motor)
    print(f"\n[Sucesso] Motor '{modelo}' cadastrado com ID {proximo_id}!")
    proximo_id += 1


def listar_motores():
    print("\n--- LISTA DE MOTORES CADASTRADOS ---")
    if not motores:
        print("Nenhum motor cadastrado no momento.")
        return

    print(
        f"{'ID':<4} | {'Modelo':<15} | {'Fabricante':<15} | {'Potência':<10} | {'RPM':<8} | {'Tensão'}"
    )
    print("-" * 72)

    for m in motores:
        print(
            f"{m['id']:<4} | {m['modelo']:<15} | {m['fabricante']:<15} | "
            f"{m['potencia_cv']:<7} cv | {m['rotacao_rpm']:<8} | {m['tensao']}"
        )


def buscar_motor():
    print("\n--- BUSCAR MOTOR ---")
    termo = input("Digite o ID ou parte do Modelo/Fabricante: ").strip().lower()

    encontrados = [
        m
        for m in motores
        if termo == str(m["id"])
        or termo in m["modelo"].lower()
        or termo in m["fabricante"].lower()
    ]

    if not encontrados:
        print("Nenhum motor encontrado com esse critério.")
        return

    for m in encontrados:
        print(
            f"ID: {m['id']} | Modelo: {m['modelo']} | Fab: {m['fabricante']} | "
            f"{m['potencia_cv']} cv | {m['rotacao_rpm']} RPM | {m['tensao']}"
        )


def atualizar_motor():
    listar_motores()
    if not motores:
        return

    try:
        id_alvo = int(input("\nDigite o ID do motor que deseja atualizar: "))
    except ValueError:
        print("[Erro] ID inválido.")
        return

    for m in motores:
        if m["id"] == id_alvo:
            print(
                f"\nEditando '{m['modelo']}' (pressione Enter para manter o valor atual):"
            )

            novo_modelo = input(f"Modelo [{m['modelo']}]: ").strip()
            novo_fab = input(f"Fabricante [{m['fabricante']}]: ").strip()
            nova_pot = input(f"Potência cv [{m['potencia_cv']}]: ").strip()
            nova_rot = input(f"Rotação RPM [{m['rotacao_rpm']}]: ").strip()
            nova_tensao = input(f"Tensão [{m['tensao']}]: ").strip()

            if novo_modelo:
                m["modelo"] = novo_modelo
            if novo_fab:
                m["fabricante"] = novo_fab
            if nova_tensao:
                m["tensao"] = nova_tensao

            try:
                if nova_pot:
                    m["potencia_cv"] = float(nova_pot)
                if nova_rot:
                    m["rotacao_rpm"] = int(nova_rot)
            except ValueError:
                print("[Aviso] Valores numéricos inválidos foram ignorados.")

            print("\n[Sucesso] Dados atualizados!")
            return

    print(f"[Erro] Motor com ID {id_alvo} não encontrado.")


def remover_motor():
    listar_motores()
    if not motores:
        return

    try:
        id_alvo = int(input("\nDigite o ID do motor que deseja remover: "))
    except ValueError:
        print("[Erro] ID inválido.")
        return

    for i, m in enumerate(motores):
        if m["id"] == id_alvo:
            removido = motores.pop(i)
            print(f"\n[Sucesso] Motor '{removido['modelo']}' removido.")
            return

    print(f"[Erro] Motor com ID {id_alvo} não encontrado.")


def popular_dados_teste():
    """Adiciona alguns registros iniciais para facilitar os testes."""
    global proximo_id
    exemplos = [
        {
            "id": 1,
            "modelo": "W22 IR3",
            "fabricante": "WEG",
            "potencia_cv": 10.0,
            "rotacao_rpm": 1750,
            "tensao": "220/380V",
        },
        {
            "id": 2,
            "modelo": "W22 Magnet",
            "fabricante": "WEG",
            "potencia_cv": 25.0,
            "rotacao_rpm": 3540,
            "tensao": "380/660V",
        },
        {
            "id": 3,
            "modelo": "1LE0",
            "fabricante": "Siemens",
            "potencia_cv": 5.0,
            "rotacao_rpm": 1160,
            "tensao": "220/380V",
        },
    ]
    motores.extend(exemplos)
    proximo_id = 4


def menu():
    popular_dados_teste()  # Remova esta linha se quiser iniciar com a lista vazia

    while True:
        print("\n===============================")
        print("   SISTEMA DE MOTORES (TESTE)  ")
        print("===============================")
        print("1. Cadastrar motor")
        print("2. Listar todos os motores")
        print("3. Buscar motor")
        print("4. Atualizar motor")
        print("5. Remover motor")
        print("0. Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_motor()
        elif opcao == "2":
            listar_motores()
        elif opcao == "3":
            buscar_motor()
        elif opcao == "4":
            atualizar_motor()
        elif opcao == "5":
            remover_motor()
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("[Erro] Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()