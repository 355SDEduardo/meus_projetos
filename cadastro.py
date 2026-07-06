import json
import os
from typing import Dict, Any, Optional, List

class CadastroManagerJSON:
    def __init__(self, arquivo_db: str = "banco_dados.json"):
        """
        Inicializa o gerenciador definindo o caminho do arquivo JSON que atuará como banco de dados.
        """
        self.arquivo_db = arquivo_db
        self._garantir_banco_existe()

    def _garantir_banco_existe(self):
        """Método interno para garantir que o arquivo JSON exista com a estrutura básica."""
        if not os.path.exists(self.arquivo_db):
            with open(self.arquivo_db, 'w', encoding='utf-8') as f:
                json.dump({"cadastros": []}, f, indent=4, ensure_ascii=False)

    def _ler_todos(self) -> List[Dict[str, Any]]:
        """Método auxiliar para ler todos os dados do arquivo."""
        try:
            with open(self.arquivo_db, 'r', encoding='utf-8') as f:
                dados = json.load(f)
                return dados if dados is not None else []
        except (json.JSONDecodeError, FileNotFoundError):
            return []
        
    def _gerar_proximo_id(self, cadastros: List[Dict[str, Any]]) -> str:
            """
            Analisa os cadastros atuais e gera o próximo ID sequencial.
            """
            if not cadastros:
                return "1"  # Se o banco estiver vazio, começa do 1
            
            ids_existentes = []
            for registro in cadastros:
                if "_id" in registro:
                    try:
                        # Convertemos para inteiro para garantir a ordenação matemática correta
                        ids_existentes.append(int(registro["_id"]))
                    except ValueError:
                        # Ignora caso haja algum ID corrompido ou string pura (ex: UUID)
                        continue
            
            if not ids_existentes:
                return "1"
                
            # Encontra o maior ID atual e soma 1
            maior_id = max(ids_existentes)
            proximo_id = maior_id + 1
            
            return str(proximo_id)
    
    def _salvar_todos(self, cadastros: List[Dict[str, Any]]):
        """Método auxiliar para persistir a lista completa de volta no arquivo."""
        with open(self.arquivo_db, 'w', encoding='utf-8') as f:
            json.dump({"cadastros": cadastros}, f, indent=17, ensure_ascii=False)
    

    def adicionar(self, dados: Dict[str, Any]) -> str:
        """
        Insere um novo cadastro. Gera um ID único via UUID (simulando o ObjectId do NoSQL).
        Retorna o ID gerado.
        """
        cadastros = self._ler_todos()
        
        # Gera um ID único em formato string
        #id_unico = 
        
        # Copia os dados e insere o ID no documento (característica de bancos NoSQL)
        novo_registro = dados.copy()
        #novo_registro["_id"] = id_unico
        
        cadastros.append(novo_registro)
        self._salvar_todos(cadastros)
        #return id_unico

    def alterar(self, id_cadastro: str, novos_dados: Dict[str, Any]) -> bool:
        """
        Busca o documento pelo '_id' e atualiza apenas os campos enviados, mantendo o resto.
        Retorna True se alterou com sucesso.
        """
        cadastros = self._ler_todos()
        alterado = False

        for registro in cadastros:
            if registro.get("_id") == id_cadastro:
                # Atualiza os campos existentes ou adiciona novos (comportamento similar ao $set do MongoDB)
                registro.update(novos_dados)
                alterado = True
                break

        if alterado:
            self._salvar_todos(cadastros)
        
        return alterado

    def deletar(self, id_cadastro: str) -> bool:
        """
        Remove o documento com o '_id' correspondente da lista.
        Retorna True se a remoção foi concluída.
        """
        cadastros = self._ler_todos()
        # Filtra a lista mantendo apenas quem NÃO tem o ID informado
        nova_lista = [r for r in cadastros if r.get("_id") != id_cadastro]
        
        deletado = len(nova_lista) < len(cadastros)
        
        if deletado:
            self._salvar_todos(nova_lista)
            
        return deletado

    def buscar_por_id(self, id_cadastro: str) -> Optional[Dict[str, Any]]:
        """
        Retorna o dicionário completo do cadastro encontrado ou None se não existir.
        """
        cadastros = self._ler_todos()
        for registro in cadastros:
            if registro.get("_id") == id_cadastro:
                return registro
        return None
    # Identificação: id
    # Campos:
    # - NCM
    # - UF
    # - Capitulo TIPI
    # - Posição TIPI
    # - Suposição TIPI
    # - Subitem TIPI
    # - Alíquota interna
    # - Alíquota interestadual
    # - Base Reduzida
    # - Diferimento
    # - FCP
    # - Isenção
    # - Não incidência
    # - ST
    # - Suspensão

