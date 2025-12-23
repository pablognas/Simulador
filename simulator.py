"""Simulador simples de rede em camadas usando a classe Sensor.

Fornece:
- build_layered_network(num_layers): cria sensores organizados por camadas (layer 0 tem 1 nó, layer 1 tem 2, ...)
- send_to_neighbors(sensor_id, network, message): envia uma mensagem para os nós vizinhos (adiciona a caixa de entrada dos vizinhos)

Esta implementação é intencionalmente simples e faz suposições razoáveis sobre como mapear pais/filhos.
"""
from typing import Dict, Any, List
import inspect
from random import randint

from sensor import Sensor


def build_layered_network(nodes_per_layer: list= None) -> Dict[str, Any]:
    """Cria uma rede em camadas.

    - nodes_per_layer: uma lista/tupla de inteiros com tamanho num_layers especificando
      quantos nós cada camada tem.

    Regras de vizinhanças:
    - Vizinhos na mesma camada: índice adjacente (j-1, j+1)
    - Para mapear pais/filhos entre camadas com diferentes contagens, usamos um
      mapeamento proporcional: para um nó j na camada A (tamanho nA), seus
      pais na camada B (tamanho nB) são os nós cujos índices correspondem
      aproximadamente à mesma fração (floor/ceil de j * nB/nA).

    Retorna: dict com 'sensors', 'inboxes' e 'neighbors'.
    """
    num_layers = len(nodes_per_layer)
    if num_layers < 1:
        raise ValueError("num_layers deve ser >= 1")

    sensors: Dict[str, Sensor] = {}

    # criar sensores
    for layer in range(num_layers+1):
        if layer == 0:
            s = Sensor(id="BS", energia=0.0, ciclos_para_carregar=0, id_pai=-1, ids_filhos=[], camada=layer)
        else:
            for idx in range(nodes_per_layer[layer-1]):
                sid = f"L{layer}_N{idx}"
            s = Sensor(id=sid, energia=0.0, ciclos_para_carregar=randint(1,10), id_pai=None, ids_filhos=[], camada=layer)
        sensors[s.id] = s

    return {"sensors": sensors}


def send_to_neighbors(sensor_id: str, network: Dict[str, Any], message: Any, include_self: bool = False) -> List[str]:
    """Envia uma mensagem para todos os vizinhos do `sensor_id`.

    A mensagem é adicionada nas caixas de entrada (`network['inboxes']`) dos vizinhos.
    Retorna a lista de ids que receberam a mensagem.
    """
    if 'neighbors' not in network or 'inboxes' not in network:
        raise ValueError("network deve conter as chaves 'neighbors' e 'inboxes'")

    nbrs = network['neighbors'].get(sensor_id, [])
    sent = []
    for nid in nbrs:
        network['inboxes'][nid].append({'from': sensor_id, 'msg': message})
        sent.append(nid)

    if include_self:
        network['inboxes'][sensor_id].append({'from': sensor_id, 'msg': message})
        sent.append(sensor_id)

    return sent


def get_inbox(sensor_id: str, network: Dict[str, Any]) -> List[Any]:
    """Retorna a caixa de entrada do nó (lista de mensagens)."""
    return network['inboxes'].get(sensor_id, [])

def rodaCiclo(network: Dict[str, Any]) -> Dict[str, Any]:
    """Roda um ciclo de operação na rede."""
    sensors: Dict[str, Sensor] = network['sensors']
    for sensor in sensors.values():
        print(inspect.currentframe().f_lineno,sensor)
    return network


if __name__ == '__main__':
    # Demo rápido: construir 3 camadas e enviar uma mensagem a partir do nó raiz
    ciclos = 1000
    while True:
        try:
            camadas = int(input("Número de camadas (>=1): "))
            if camadas >= 1:
                break
            else:
                print("Por favor, insira um número inteiro >= 1.")
        except ValueError:
            print("Entrada inválida. Por favor, insira um número inteiro.")
    nosCamada = []
    for i in range(camadas):
        while True:
            try:
                n = int(input(f"Número de nós na camada {i+1} (>=1): "))
                if n >= 1:
                    nosCamada.append(n)
                    break
                else:
                    print("Por favor, insira um número inteiro >= 1.")
            except ValueError:
                print("Entrada inválida. Por favor, insira um número inteiro.")
    wsn = build_layered_network(nosCamada)
    rodaCiclo(wsn)
    # for ciclo in range(ciclos):
    #     wsn = rodaCiclo(wsn)
    # print(inspect.currentframe().f_lineno,wsn)

    # net = build_layered_network(3)
    # sent = send_to_neighbors('L0_N0', net, 'Olá vizinhos')
    # print('Mensagens enviadas para:', sent)
    # for nid, inbox in net['inboxes'].items():
    #     if inbox:
    #         print(f"{nid} recebeu: {inbox}")
