import json
import xml.etree.ElementTree as ET

class LeitorXMLNFe:
    def __init__(self, caminho_xml):
        """Inicializa a classe carregando o arquivo XML e definindo o namespace."""
        self.tree = ET.parse(caminho_xml)
        self.root = self.tree.getroot()
        # Mapeamento do namespace padrão da NF-e
        self.ns = {'nfe': 'http://www.portalcms.com.br/nfe' if 'cplug' in caminho_xml else 'http://www.portalfiscal.inf.br/nfe'}

    def extrair_produtos(self):
        """Método que vai varrer os produtos (det) e retornar uma lista."""
        lista_produtos = []
        
        # Aqui dentro vai o nosso loop 'for item in self.root.findall(...)'
        # que desenvolvemos no passo anterior!
        for item in self.root.findall('.//nfe:det', self.ns):

            cod_product = item.find('nfe:prod/nfe:cProd', self.ns).text
            cean = item.find('nfe:prod/nfe:cEAN', self.ns).text
            name = item.find('nfe:prod/nfe:xProd', self.ns).text
            ncm = item.find('nfe:prod/nfe:NCM', self.ns).text
            cfop = item.find('nfe:prod/nfe:CFOP', self.ns).text
            ucom = item.find('nfe:prod/nfe:uCom', self.ns).text
            qcom = item.find('nfe:prod/nfe:qCom', self.ns).text
            vuncom = item.find('nfe:prod/nfe:vUnCom', self.ns).text
            vprod = item.find('nfe:prod/nfe:vProd', self.ns).text
            ceantrib = item.find('nfe:prod/nfe:cEANTrib', self.ns).text
            utrib = item.find('nfe:prod/nfe:uTrib', self.ns).text
            qtrib = item.find('nfe:prod/nfe:qTrib', self.ns).text
            vuntrib = item.find('nfe:prod/nfe:vUnTrib', self.ns).text
            indtot = item.find('nfe:prod/nfe:indTot', self.ns).text
            nitemped = item.find('nfe:prod/nfe:nItemPed', self.ns).text

            produto = {
                'cod_product': cod_product,
                'cean': cean,
                'name': name,
                'ncm': ncm,
                'cfop': cfop,
                'ucom': ucom,
                'qcom': qcom,
                'vuncom': vuncom,
                'vprod': vprod,
                'ceantrib': ceantrib,
                'utrib': utrib,
                'qtrib': qtrib,
                'vuntrib': vuntrib,
                'indtot': indtot,
                'nitemped': nitemped
            }

            lista_produtos.append(produto)
        with open('produtos.json', 'w', encoding='utf-8') as arquivo:
            json.dump(lista_produtos, arquivo)
