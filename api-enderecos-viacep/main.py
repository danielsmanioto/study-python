"""
API ViaCEP - Consulta de Endereços por CEP
Integração com a API pública ViaCEP para buscar endereços brasileiros
"""

import requests
from typing import Optional, Dict, Any


class ViaCEPClient:
    """Cliente para consumir a API ViaCEP"""
    
    BASE_URL = "https://viacep.com.br/ws"
    
    @staticmethod
    def buscar_endereco(cep: str) -> Optional[Dict[str, Any]]:
        """
        Busca endereço por CEP na API ViaCEP
        
        Args:
            cep (str): CEP no formato "12345-678" ou "12345678"
        
        Returns:
            Dict com dados do endereço ou None se não encontrado
            
        Exemplo:
            >>> resultado = ViaCEPClient.buscar_endereco("01310100")
            >>> print(resultado)
            {
                'cep': '01310-100',
                'logradouro': 'Avenida Paulista',
                'bairro': 'Bela Vista',
                'localidade': 'São Paulo',
                'uf': 'SP',
                'ibge': '3550308',
                'gia': '',
                'ddd': '11',
                'siafi': '7107'
            }
        """
        try:
            # Remove caracteres especiais do CEP
            cep_limpo = cep.replace("-", "").strip()
            
            # Valida se é um CEP válido (8 dígitos)
            if not cep_limpo.isdigit() or len(cep_limpo) != 8:
                print(f"❌ CEP inválido: {cep}")
                return None
            
            # Faz a requisição
            url = f"{ViaCEPClient.BASE_URL}/{cep_limpo}/json"
            resposta = requests.get(url, timeout=5)
            
            # Verifica status code
            if resposta.status_code != 200:
                print(f"❌ Erro na requisição: {resposta.status_code}")
                return None
            
            # Converte para JSON
            dados = resposta.json()
            
            # Verifica se retornou erro (CEP não encontrado)
            if dados.get("erro"):
                print(f"❌ CEP não encontrado: {cep}")
                return None
            
            print(f"✅ CEP encontrado: {cep}")
            return dados
        
        except requests.exceptions.Timeout:
            print("❌ Timeout na requisição")
            return None
        except requests.exceptions.RequestException as e:
            print(f"❌ Erro na requisição: {e}")
            return None
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")
            return None
    
    @staticmethod
    def buscar_multiplos_ceps(ceps: list) -> Dict[str, Optional[Dict]]:
        """
        Busca múltiplos CEPs
        
        Args:
            ceps (list): Lista de CEPs
            
        Returns:
            Dicionário com CEP como chave e dados como valor
        """
        resultados = {}
        for cep in ceps:
            resultados[cep] = ViaCEPClient.buscar_endereco(cep)
        return resultados
    
    @staticmethod
    def formatar_endereco(dados: Dict[str, Any]) -> str:
        """
        Formata dados do endereço em string legível
        
        Args:
            dados (Dict): Dicionário com dados do endereço
            
        Returns:
            String formatada do endereço
        """
        if not dados:
            return "Endereço não disponível"
        
        endereco = f"""
╔══════════════════════════════════════════╗
║ ENDEREÇO ENCONTRADO                      ║
╠══════════════════════════════════════════╣
║ CEP:        {dados.get('cep', 'N/A'):<30} ║
║ Logradouro: {dados.get('logradouro', 'N/A'):<30} ║
║ Número:     {'N/A':<30} ║
║ Bairro:     {dados.get('bairro', 'N/A'):<30} ║
║ Cidade:     {dados.get('localidade', 'N/A'):<30} ║
║ Estado:     {dados.get('uf', 'N/A'):<30} ║
║ DDD:        {dados.get('ddd', 'N/A'):<30} ║
╚══════════════════════════════════════════╝
"""
        return endereco


def main():
    """Função principal com exemplos de uso"""
    
    print("🏠 Consulta de Endereços - API ViaCEP\n")
    
    # Exemplo 1: Buscar um CEP
    print("=" * 50)
    print("EXEMPLO 1: Buscar um CEP")
    print("=" * 50)
    cep_exemplo = "01310-100"  # Avenida Paulista, São Paulo
    resultado = ViaCEPClient.buscar_endereco(cep_exemplo)
    if resultado:
        print(ViaCEPClient.formatar_endereco(resultado))
    
    # Exemplo 2: Buscar múltiplos CEPs
    print("\n" + "=" * 50)
    print("EXEMPLO 2: Buscar múltiplos CEPs")
    print("=" * 50)
    ceps = [
        "20040020",  # Centro, Rio de Janeiro
        "30130100",  # Centro, Belo Horizonte
        "50010000",  # Centro, Recife
    ]
    
    resultados = ViaCEPClient.buscar_multiplos_ceps(ceps)
    for cep, dados in resultados.items():
        if dados:
            print(f"\nCEP: {cep}")
            print(f"Endereço: {dados.get('logradouro', 'N/A')}")
            print(f"Bairro: {dados.get('bairro', 'N/A')}")
            print(f"Cidade: {dados.get('localidade', 'N/A')} - {dados.get('uf', 'N/A')}")
    
    # Exemplo 3: Menu interativo
    print("\n" + "=" * 50)
    print("EXEMPLO 3: Menu Interativo")
    print("=" * 50)
    while True:
        cep = input("\n📮 Digite um CEP (ou 'sair' para encerrar): ").strip()
        
        if cep.lower() == "sair":
            print("👋 Até logo!")
            break
        
        resultado = ViaCEPClient.buscar_endereco(cep)
        if resultado:
            print(ViaCEPClient.formatar_endereco(resultado))


if __name__ == "__main__":
    main()
