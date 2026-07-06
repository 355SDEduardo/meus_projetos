from database import ClienteDatabase


def main() -> None:
    banco = ClienteDatabase("empresa.db")

    # CREATE
    try:
        cliente_id = banco.criar_cliente(
            nome="Empresa Exemplo Ltda.",
            cpf_cnpj="12.345.678/0001-90",
            email="contato@empresaexemplo.com.br"
        )

        print(f"Cliente cadastrado com ID {cliente_id}")

    except ValueError as erro:
        print(erro)

    # READ - listar
    clientes = banco.listar_clientes()

    print("\nClientes cadastrados:")

    for cliente in clientes:
        print(
            cliente["id"],
            cliente["nome"],
            cliente["cpf_cnpj"],
            cliente["email"],
            cliente["ativo"]
        )

    # READ - buscar por ID
    cliente = banco.buscar_cliente_por_id(1)

    if cliente:
        print("\nCliente encontrado:")
        print(cliente)
    else:
        print("\nCliente não encontrado.")

    # UPDATE
    atualizado = banco.atualizar_cliente(
        cliente_id=1,
        nome="Empresa Exemplo Comércio Ltda.",
        cpf_cnpj="12.345.678/0001-90",
        email="financeiro@empresaexemplo.com.br",
        ativo=True
    )

    print("\nAtualizado:", atualizado)

    # Exclusão lógica
    inativado = banco.inativar_cliente(1)

    print("Inativado:", inativado)

    # DELETE definitivo
    # excluido = banco.excluir_cliente(1)
    # print("Excluído:", excluido)


if __name__ == "__main__":
    main()