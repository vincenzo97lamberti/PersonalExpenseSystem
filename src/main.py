# ==============================================================================
# PROGETTO FINALE: Sistema di Gestione delle Spese Personali e del Budget
# Linguaggio: Python 3 | Database: SQLite (libreria standard sqlite3)
# ==============================================================================

import sqlite3
from pathlib import Path
from datetime import datetime

# Definizione dei percorsi dei file
CARTELLA_PROGETTO = Path(__file__).resolve().parent.parent
FILE_SQL = CARTELLA_PROGETTO / "sql" / "database.sql"
FILE_DATI = CARTELLA_PROGETTO / "sql" / "dati_esempio.sql"
FILE_DB = CARTELLA_PROGETTO / "spese.db"

def crea_database():
    conn = sqlite3.connect(FILE_DB)
    # Abilita il supporto per le chiavi esterne con PRAGMA foreign_keys = ON
    conn.execute("PRAGMA foreign_keys = ON")

    # Esegui lo script SQL per creare le tabelle e inserire i dati iniziali (DDL)
    with open(FILE_SQL, "r", encoding="utf-8") as f:
        conn.executescript(f.read())

    # Esegui lo script SQL per inserire i dati iniziali (DML)
    with open(FILE_DATI, "r", encoding="utf-8") as f:
        conn.executescript(f.read())

    conn.commit()
    return conn

# Funzioni per la gestione delle categorie, delle spese e dei report
def gestione_categorie(conn): #gestisce le categorie di spesa

    # Chiede all'utente di inserire il nome della nuova categoria e rimuove eventuali spazi bianchi iniziali e finali
    nome_categoria = input("Nome della nuova categoria: ").strip()
    
    # Controlla se il nome della categoria è vuoto
    if nome_categoria == "":
        print("Errore: il nome della categoria non può essere vuoto.")
        return

    # Controlla se la categoria esiste già nel database
    id_categoria = select_id_categoria(conn, nome_categoria)
    if id_categoria is not None:
        print("Errore: la categoria esiste già.")
        return

    # Inserisce la nuova categoria nel database
    conn.execute("INSERT INTO categorie (nome) VALUES (?)", (nome_categoria,))
    conn.commit()
    print("Categoria inserita correttamente.")

def inserisci_spesa(conn): #inserisce una nuova spesa nel database
    
    # Chiede all'utente di inserire la data della spesa e rimuove eventuali spazi bianchi iniziali e finali
    data = input("Data (YYYY-MM-DD): ").strip()

    # Controlla se la data è valida nel formato YYYY-MM-DD
    if not valida_data3(data):
        print("Errore: la data non è valida, usa il formato YYYY-MM-DD.")
        return
    
    # Chiede all'utente di inserire l'importo e rimuove eventuali spazi bianchi iniziali e finali
    txt_importo = input("Importo: ").strip()
    importo = valida_importo(txt_importo)
    if importo is None:
        return

    # Chiede all'utente di inserire il nome della categoria e rimuove eventuali spazi bianchi iniziali e finali
    nome_categoria = input("Nome della categoria: ").strip()

    # Controlla se il nome della categoria è vuoto
    if nome_categoria == "":
        print("Errore: il nome della categoria non può essere vuoto.")
        return

    # Controlla se la categoria esiste nel database e ottiene il suo ID
    id_categoria = select_id_categoria(conn, nome_categoria)
    if id_categoria is None:
        print("Errore: la categoria non esiste.")
        return

    # La descrizione è opzionale, quindi se l'utente non inserisce nulla, viene impostata a None
    descrizione = input("Descrizione (opzionale): ").strip() or None

    # Inserisce la spesa nel database
    conn.execute(
        "INSERT INTO spese (data, importo, id_categoria, descrizione) VALUES (?, ?, ?, ?)",
        (data, importo, id_categoria, descrizione),
    )
    conn.commit()
    print("Spesa inserita correttamente.")

def definisci_budget(conn): #definisce o modifica il budget mensile per una categoria

    # Chiede all'utente di inserire il mese per il quale definire il budget e rimuove eventuali spazi bianchi iniziali e finali
    mese = input("Mese (YYYY-MM): ").strip()
    if not valida_data2(mese):
        print("Errore: la data non è valida, usa il formato YYYY-MM.")
        return

    # Chiede all'utente di inserire il nome della categoria e rimuove eventuali spazi bianchi iniziali e finali
    nome_categoria = input("Nome della categoria: ").strip()

    # Controlla se il nome della categoria è vuoto
    if nome_categoria == "":
        print("Errore: il nome della categoria non può essere vuoto.")
        return

    # Controlla se la categoria esiste nel database e ottiene il suo ID
    id_categoria = select_id_categoria(conn, nome_categoria)

    # Controlla se la categoria esiste nel database
    if id_categoria is None:
        print("Errore: la categoria non esiste.")
        return

    # Chiede all'utente di inserire l'importo del budget e rimuove eventuali spazi bianchi iniziali e finali
    txt_importo = input("Importo del budget: ").strip()

    # Controlla se l'importo è valido e maggiore di zero
    importo = valida_importo(txt_importo)
    if importo is None:
        return

    # Controlla se esiste già un budget per il mese e la categoria specificati
    cur = conn.execute(
        "SELECT id FROM budget WHERE mese = ? AND id_categoria = ?",
        (mese, id_categoria),
    )
    budget_esistente = cur.fetchone()

    # Se non esiste un budget per il mese e la categoria specificati, inserisce un nuovo record nel database. Altrimenti, aggiorna l'importo del budget esistente.
    if budget_esistente is None:
        conn.execute(
            "INSERT INTO budget (mese, id_categoria, importo) VALUES (?, ?, ?)",
            (mese, id_categoria, importo),
        )
        print("Budget mensile salvato correttamente.")
    else:
        conn.execute(
            "UPDATE budget SET importo = ? WHERE id = ?",
            (importo, budget_esistente[0]),
        )
        print("Budget mensile modificato correttamente.")
    conn.commit()

def visualizza_report(conn): #visualizza i report delle spese e del budget
    while True:
        print("-------------------------")
        print("MENU REPORT")
        print()
        print("1. Totale spese per categoria")
        print("2. Spese mensili vs budget")
        print("3. Elenco completo delle spese ordinate per data")
        print("4. Ritorna al menu principale")
        print("-------------------------")

        scelta = input("Inserisci la tua scelta: ")

        match scelta:
            case "1":
                report_totale_per_categoria(conn)
            case "2":
                report_spese_vs_budget(conn)
            case "3":
                report_elenco_spese(conn)
            case "4":
                break
            case _:
                print("Scelta non valida. Riprovare.")

#funzioni per i report
def report_totale_per_categoria(conn): #mostra il totale delle spese per ogni categoria

    # Esegue una query SQL per ottenere il totale delle spese per ogni categoria, raggruppate per nome della categoria e ordinate alfabeticamente
    cur = conn.execute("""
        SELECT c.nome, SUM(s.importo)
        FROM spese s
        JOIN categorie c ON s.id_categoria = c.id
        GROUP BY c.nome
        ORDER BY c.nome
    """)
    righe = cur.fetchall()

    # Controlla se ci sono righe nel risultato della query. Se non ci sono, stampa un messaggio e termina la funzione
    if not righe:
        print("Nessuna spesa registrata.")
        return

    # Stampa l'intestazione del report con i nomi delle colonne "Categoria" e "Totale Speso", allineati a sinistra e separati da punti
    print("Categoria".ljust(20, ".") + "Totale Speso")

    # Stampa le righe del report, con il nome della categoria allineato a sinistra e il totale speso convertito in stringa
    for nome, totale in righe:
        print(f"{nome:.<20} {totale:.2f}")

def report_elenco_spese(conn): #mostra l'elenco completo delle spese ordinate per data
    
    # Esegue una query SQL per ottenere l'elenco completo delle spese, con la data, il nome della categoria, l'importo e la descrizione, ordinate per data
    cur = conn.execute("""
        SELECT s.data, c.nome, s.importo, s.descrizione
        FROM spese s
        JOIN categorie c ON s.id_categoria = c.id
        ORDER BY s.data
    """)
    righe = cur.fetchall()

    # Controlla se ci sono righe nel risultato della query. Se non ci sono, stampa un messaggio e termina la funzione
    if not righe:
        print("Nessuna spesa registrata.")
        return

    # Stampa l'intestazione del report con i nomi delle colonne "Data", "Categoria", "Importo" e "Descrizione", allineati a sinistra e separati da spazi
    print("Data".ljust(13) + "Categoria".ljust(19) + "Importo".ljust(11) + "Descrizione")
    print("-" * 62)

    # Stampa le righe del report, con la data, il nome della categoria, l'importo e la descrizione. Se la descrizione è None, viene sostituita con un trattino "-"
    for data, categoria, importo, descrizione in righe:
        if descrizione is None:
            descrizione = ("-")
        print(f"{data:<12} {categoria:<18} {importo:<10.2f} {descrizione}")


def report_spese_vs_budget(conn): #mostra le spese mensili rispetto al budget definito per ogni categoria

    # Esegue una query SQL per ottenere il mese, il nome della categoria, l'importo del budget e la somma delle spese per ogni categoria e mese.
    # Se non ci sono spese per una categoria in un mese, la somma delle spese sarà 0 grazie alla funzione COALESCE.
    # I risultati sono raggruppati per ID del budget e ordinati per mese e nome della categoria
    cur = conn.execute("""
        SELECT b.mese, c.nome, b.importo, COALESCE(SUM(s.importo), 0)
        FROM budget b
        JOIN categorie c ON b.id_categoria = c.id
        LEFT JOIN spese s ON s.id_categoria = b.id_categoria
                         AND substr(s.data, 1, 7) = b.mese
        GROUP BY b.id
        ORDER BY b.mese, c.nome
    """)
    righe = cur.fetchall()

    # Controlla se ci sono righe nel risultato della query. Se non ci sono, stampa un messaggio e termina la funzione
    if not righe:
        print("Nessun budget definito.")
        return

    # Stampa l'intestazione del report con i nomi delle colonne "Mese", "Categoria", "Budget", "Speso" e "Stato", allineati a sinistra e separati da spazi
    for mese, categoria, budget, speso in righe:
        if speso > budget:
            stato = "SUPERAMENTO BUDGET"
        else:
            stato = "DENTRO IL BUDGET"

        print("-------------------------")
        print(f"Mese: {mese}")
        print(f"Categoria: {categoria}")
        print(f"Budget: {budget:.2f}")
        print(f"Speso: {speso:.2f}")
        print(f"Stato: {stato}")

#funzioni ripetute per la validazione dei dati
def valida_data3(data): #controlla se la data è valida nel formato YYYY-MM-DD
    
    # Prova a convertire la stringa della data in un oggetto datetime utilizzando il formato specificato. Se la conversione ha successo, la data è valida e la funzione restituisce True.
    # Altrimenti, viene sollevata un'eccezione ValueError e la funzione restituisce False.
    # Richiede il formato completo, con gli zeri iniziali, come il vincolo CHECK del database
    if len(data) != 10 or not data.replace("-", "").isdigit():
        return False

    try:
        datetime.strptime(data, "%Y-%m-%d")
        return True
    except ValueError:
        return False
    
def valida_data2(data): #controlla se la data è valida nel formato YYYY-MM

    # Prova a convertire la stringa della data in un oggetto datetime utilizzando il formato specificato. Se la conversione ha successo, la data è valida e la funzione restituisce True.
    # Altrimenti, viene sollevata un'eccezione ValueError e la funzione restituisce False.    
    # Richiede il formato completo, con gli zeri iniziali, come il vincolo CHECK del database
    if len(data) != 7 or not data.replace("-", "").isdigit():
        return False

    try:
        datetime.strptime(data, "%Y-%m")
        return True
    except ValueError:
        return False

def valida_importo(txt_importo): #controlla se l'importo è valido e maggiore di zero
    
    # Prova a convertire la stringa dell'importo in un numero float, sostituendo eventuali virgole con punti decimali. Se la conversione ha successo, l'importo è valido.
    # Altrimenti, viene sollevata un'eccezione ValueError e la funzione stampa un messaggio di errore e restituisce None.
    try:
        cifra = float(txt_importo.replace(",", "."))
    except ValueError:
        print("Errore: l'importo deve essere un numero.")
        return None

    # Controlla se l'importo è maggiore di zero
    if cifra <= 0:
        print("Errore: l'importo deve essere maggiore di zero.")
        return None

    return cifra

def select_id_categoria(conn, nome_categoria): #controlla se la categoria esiste ne restituisce l'id
    
    # Esegue una query SQL per selezionare l'ID della categoria con il nome specificato. Se la categoria esiste, restituisce l'ID; altrimenti, restituisce None.
    cur = conn.execute("SELECT id FROM categorie WHERE nome = ? COLLATE NOCASE", (nome_categoria,))
    riga = cur.fetchone()
    return riga[0] if riga is not None else None

# Funzione principale del programma
conn = crea_database()
print("Benvenuto nel Sistema Spese Personali")
while True:
    print("-------------------------")
    print("SISTEMA SPESE PERSONALI")
    print("-------------------------")
    print("1. Gestione Categorie")
    print("2. Inserisci Spesa")
    print("3. Definisci Budget Mensile")
    print("4. Visualizza Report")
    print("5. Esci")
    print("-------------------------")

    scelta = input("Inserisci la tua scelta: ")

    match scelta:
        case "1":
            gestione_categorie(conn)
        case "2":
            inserisci_spesa(conn)
        case "3":
            definisci_budget(conn)
        case "4":
            visualizza_report(conn)
        case "5":
            print("Arrivederci")
            break
        case _:
            print("Scelta non valida. Riprovare.")
conn.close()