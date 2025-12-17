from enum import Enum

class GameRegion(Enum):
    CN = "cn"
    KR = "kr"
    TW = "tw"
    JP = "jp"
    EN = "en"
    SEA = "sea"

    @staticmethod
    def from_str(label: str) -> 'GameRegion':
        label = label.lower()
        if label in ('cn'):
            return GameRegion.CN
        elif label in ('kr'):
            return GameRegion.KR
        elif label in ('tw'):
            return GameRegion.TW
        elif label in ('jp'):
            return GameRegion.JP
        elif label in ('en'):
            return GameRegion.EN
        elif label in ('sea'):
            return GameRegion.SEA
        else:
            raise ValueError(f"Unknown region label: {label}")