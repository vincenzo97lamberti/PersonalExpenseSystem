# **Sistema di gestione delle spese personali e del budget**
Applicazione da console sviluppata in Python 3 con persistenza su database relazionale SQLite per la registrazione delle spese giornaliere, la gestione delle categorie, l'impostazione di budget mensili e la consultazione di report riepilogativi.

# **Struttura del Progetto**

```
PersonalExpenseSystem/
├── src/
│   └── main.py              # Codice sorgente dell'applicazione console
├── sql/
│   ├── database.sql         # Script DDL per la creazione delle tabelle e dei vincoli
│   └── dati_esempio.sql     # Script DML per il popolamento iniziale con dati di test
├── demo/
│   └── demo_video.mp4       # Video dimostrativo del funzionamento del sistema
└── README.md                # Documentazione e istruzioni di esecuzione
```

# **Requisiti per l'Esecuzione**
* Interprete: Python 3.10 o superiore (necessario per il supporto al costrutto match / case).  
* Librerie utilizzate: esclusivamente moduli della libreria standard di Python (sqlite3, pathlib, datetime, math).  
* Dipendenze esterne: nessuna (non è richiesta l'installazione di pacchetti tramite pip né di server database esterni, poiché SQLite crea e gestisce automaticamente il file spese.db al primo avvio).

# **Istruzioni di Esecuzione**
Il programma è scritto in un linguaggio interpretato e non richiede compilazione.

1. Aprire il terminale (o Prompt dei comandi / PowerShell) e posizionarsi nella cartella principale del progetto:

```
cd PersonalExpenseSystem
```

2. Eseguire lo script principale con il seguente comando:

```
python src/main.py
```

*(Su sistemi Linux o macOS potrebbe essere necessario utilizzare `python3 src/main.py`).*

Al primo avvio, l'applicazione esegue automaticamente gli script `sql/database.sql` e `sql/dati_esempio.sql`, generando il database `spese.db` nella root del progetto con le tabelle, i vincoli di integrità e i dati di esempio precaricati.

# **Funzionalità Principali**
Dal menu principale su console è possibile accedere ai seguenti moduli:

1. **Gestione Categorie:** creazione di nuove categorie di spesa con controllo di univocità.  
2. **Inserisci Spesa:** registrazione di una spesa (data YYYY-MM-DD, importo positivo, categoria esistente e descrizione facoltativa).  
3. **Definisci Budget Mensile:** impostazione o aggiornamento del limite di spesa mensile (YYYY-MM) per una specifica categoria.  
4. **Visualizza Report:** sottomenu dedicato per consultare:  
   * Totale delle spese raggruppate per categoria;  
   * Confronto tra spese mensili e budget definito (con segnalazione di eventuale superamento);  
   * Elenco cronologico completo di tutte le spese registrate.  
5. **Esci:** chiusura sicura della connessione al database e terminazione del programma.

