#Serve para criar validar e operar endereços de rede
import ipaddress

class ValidadorIP:
    def __init__(self):
        #Cria uma lista de redes autorizadas (somente o localhost)
        self.redes_autorizadas = [
            ipaddress.ip_network("127.0.0.1/32")
        ]

    def ip_autorizado(self, ip:str) -> bool:
        try:
            #Tenta converter o endereço IP
            endereco = ipaddress.ip_address(ip)
        except ValueError:
            #Se der erro retorna falso
            return False
        
        return any(#Any retorna assim que encontrar um elemente verdadeiro numa lista
            endereco in rede for rede in self.redes_autorizadas
        )
        
