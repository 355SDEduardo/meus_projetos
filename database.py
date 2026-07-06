import sqlite3
from pathlib import Path
from typing import Optional


class ClienteDatabase:
    def __init__(self, arquivo_banco: str = "empresa.db") -> None:
        self.caminho_banco = Path(arquivo_banco)
        self.criar_tabela()

    def conectar(self) -> sqlite3.Connection:
        conexao = sqlite3.connect(self.caminho_banco)

        # Permite acessar as colunas pelo nome:
        # cliente["nome"]
        conexao.row_factory = sqlite3.Row

        # Ativa o controle de chaves estrangeiras no SQLite
        conexao.execute("PRAGMA foreign_keys = ON")

        return conexao

    # CREATE TABLE
    def criar_tabela(self) -> None:
        sql = """
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf_cnpj TEXT NOT NULL UNIQUE,
            email TEXT,
            ativo INTEGER NOT NULL DEFAULT 1,
            criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        """

        with self.conectar() as conexao:
            conexao.execute(sql)

    # CREATE
    def criar_cliente(
        self,
        nome: str,
        cpf_cnpj: str,
        email: Optional[str] = None
    ) -> int:
        sql = """
        INSERT INTO clientes (nome, cpf_cnpj, email)
        VALUES (?, ?, ?);
        """

        try:
            with self.conectar() as conexao:
                cursor = conexao.execute(
                    sql,
                    (nome.strip(), cpf_cnpj.strip(), email)
                )

                return cursor.lastrowid

        except sqlite3.IntegrityError as erro:
            raise ValueError(
                "Não foi possível cadastrar o cliente. "
                "Verifique se o CPF/CNPJ já está cadastrado."
            ) from erro

    # READ - listar todos
    def listar_clientes(self) -> list[dict]:
        sql = """
        SELECT
            id,
            nome,
            cpf_cnpj,
            email,
            ativo,
            criado_em
        FROM clientes
        ORDER BY nome;
        """

        with self.conectar() as conexao:
            registros = conexao.execute(sql).fetchall()

        return [dict(registro) for registro in registros]

    # READ - buscar por ID
    def buscar_cliente_por_id(
        self,
        cliente_id: int
    ) -> Optional[dict]:
        sql = """
        SELECT
            id,
            nome,
            cpf_cnpj,
            email,
            ativo,
            criado_em
        FROM clientes
        WHERE id = ?;
        """

        with self.conectar() as conexao:
            registro = conexao.execute(
                sql,
                (cliente_id,)
            ).fetchone()

        return dict(registro) if registro else None

    # READ - buscar por CPF/CNPJ
    def buscar_cliente_por_documento(
        self,
        cpf_cnpj: str
    ) -> Optional[dict]:
        sql = """
        SELECT
            id,
            nome,
            cpf_cnpj,
            email,
            ativo,
            criado_em
        FROM clientes
        WHERE cpf_cnpj = ?;
        """

        with self.conectar() as conexao:
            registro = conexao.execute(
                sql,
                (cpf_cnpj.strip(),)
            ).fetchone()

        return dict(registro) if registro else None

    # UPDATE
    def atualizar_cliente(
        self,
        cliente_id: int,
        nome: str,
        cpf_cnpj: str,
        email: Optional[str] = None,
        ativo: bool = True
    ) -> bool:
        sql = """
        UPDATE clientes
        SET
            nome = ?,
            cpf_cnpj = ?,
            email = ?,
            ativo = ?
        WHERE id = ?;
        """

        try:
            with self.conectar() as conexao:
                cursor = conexao.execute(
                    sql,
                    (
                        nome.strip(),
                        cpf_cnpj.strip(),
                        email,
                        int(ativo),
                        cliente_id
                    )
                )

                return cursor.rowcount > 0

        except sqlite3.IntegrityError as erro:
            raise ValueError(
                "Não foi possível atualizar o cliente. "
                "Verifique se o CPF/CNPJ já está cadastrado."
            ) from erro

    # DELETE
    def excluir_cliente(self, cliente_id: int) -> bool:
        sql = """
        DELETE FROM clientes
        WHERE id = ?;
        """

        with self.conectar() as conexao:
            cursor = conexao.execute(sql, (cliente_id,))

            return cursor.rowcount > 0

    # Exclusão lógica, normalmente mais adequada
    # para sistemas empresariais e contábeis
    def inativar_cliente(self, cliente_id: int) -> bool:
        sql = """
        UPDATE clientes
        SET ativo = 0
        WHERE id = ?;
        """

        with self.conectar() as conexao:
            cursor = conexao.execute(sql, (cliente_id,))

            return cursor.rowcount > 0