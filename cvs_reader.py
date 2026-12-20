import csv
from pathlib import Path


class CsvException(Exception):
    def __init__(self, message):
        super().__init__(message)


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):
    path = Path(chemin)
    if not path.exists():
        raise FichierIntrouvableException(f"Fichier introuvable : {chemin}")

    articles = []
    with open(path, "r", encoding="utf-8") as f:
        lecteur = csv.reader(f, delimiter=";")
        for numero, ligne in enumerate(lecteur, 1):
            if not ligne or not any(cell.strip() for cell in ligne):
                continue
            if len(ligne) != 3:
                raise LigneInvalideException(f"Ligne {numero} : 3 colonnes attendues.")
            id_, nom, prix_str = ligne
            try:
                prix = float(prix_str)
            except ValueError:
                raise LigneInvalideException(f"Ligne {numero} : prix non numérique.")
            if prix < 0:
                raise PrixNegatifException(f"Ligne {numero} : prix négatif.")
            articles.append({"id": id_, "nom": nom, "prix": prix})
    return articles