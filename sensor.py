from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


@dataclass
class Sensor:
    """Classe que representa um sensor simples.

    Atributos:
        id: identificador do sensor (str ou int)
        energia: nível de energia atual (float)
        ciclos_para_carregar: quantos ciclos são necessários para carregar (int)
        id_pai: identificador do sensor pai (opcional)
        ids_filhos: lista de identificadores dos filhos
    """

    id: Any
    energia: float = 0.0
    energia_total: int = 100
    ciclos_para_carregar: int = 0
    id_pai: Optional[Any] = None
    ids_filhos: List[Any] = field(default_factory=list)
    camada: int = None
    

    def add_child(self, child_id: Any) -> None:
        """Adiciona um id de filho se não existir."""
        if child_id not in self.ids_filhos:
            self.ids_filhos.append(child_id)

    def remove_child(self, child_id: Any) -> None:
        """Remove um id de filho se existir."""
        try:
            self.ids_filhos.remove(child_id)
        except ValueError:
            pass

    def to_dict(self) -> Dict[str, Any]:
        """Serializa o sensor para um dicionário."""
        return {
            "id": self.id,
            "energia": self.energia,
            "ciclos_para_carregar": self.ciclos_para_carregar,
            "id_pai": self.id_pai,
            "ids_filhos": list(self.ids_filhos),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Sensor":
        """Cria um Sensor a partir de um dicionário (valida chaves mínimas)."""
        return cls(
            id=data.get("id"),
            energia=float(data.get("energia", 0.0)),
            ciclos_para_carregar=int(data.get("ciclos_para_carregar", 0)),
            id_pai=data.get("id_pai"),
            ids_filhos=list(data.get("ids_filhos", [])),
        )
