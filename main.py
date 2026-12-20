from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
)


def main():
    try:
        articles = charger_csv("articles.csv")
        for a in articles:
            print(f"{a['id']} — {a['nom']} — {a['prix']} €")
    except FichierIntrouvableException as e:
        print("Fichier introuvable :", e)
    except LigneInvalideException as e:
        print("Ligne invalide :", e)
    except PrixNegatifException as e:
        print("Prix négatif :", e)


if __name__ == "__main__":
    main()