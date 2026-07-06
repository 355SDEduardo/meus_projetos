import xml.etree.ElementTree as ET
from produtos import LeitorXMLNFe
from cadastro import CadastroManagerJSON

caminho_xml = 'xml.xml'
'''
leitor = LeitorXMLNFe(caminho_xml)
produtos_extraidos = leitor.extrair_produtos()
print(produtos_extraidos)
'''

crud = CadastroManagerJSON(arquivo_db='banco_dados.json')
crud._garantir_banco_existe()



