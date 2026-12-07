-- Tabella esterna delle categorie di spesa
CREATE TABLE IF NOT EXISTS categorie (
    id INTEGER PRIMARY KEY AUTOINCREMENT, -- Chiave primaria auto-incrementale
    nome TEXT NOT NULL UNIQUE -- Vincolo di unicità e non nullità sul nome categoria
);

-- Creazione della tabella spese con vincoli di integrità referenziale e controllo dei dati
CREATE TABLE IF NOT EXISTS spese (
    id INTEGER PRIMARY KEY AUTOINCREMENT, -- Chiave primaria auto-incrementale
    data TEXT NOT NULL CHECK (data LIKE '____-__-__'), -- Vincolo formato data YYYY-MM-DD
    importo REAL NOT NULL CHECK (importo > 0), -- Vincolo importo positivo
    id_categoria INTEGER NOT NULL, -- Chiave esterna che fa riferimento alla tabella categorie
    descrizione TEXT, -- Campo opzionale per la descrizione della spesa
    FOREIGN KEY (id_categoria) REFERENCES categorie(id) -- Definizione della chiave esterna
);

-- Creazione della tabella budget con vincoli di integrità referenziale e unicità
CREATE TABLE IF NOT EXISTS budget (
    id INTEGER PRIMARY KEY AUTOINCREMENT, -- Chiave primaria auto-incrementale
    mese TEXT NOT NULL CHECK (mese LIKE '____-__'), -- Vincolo formato mese YYYY-MM
    id_categoria INTEGER NOT NULL, -- Chiave esterna che fa riferimento alla tabella categorie
    importo REAL NOT NULL CHECK (importo > 0), -- Vincolo importo positivo
    FOREIGN KEY (id_categoria) REFERENCES categorie(id), -- Definizione della chiave esterna
    UNIQUE (mese, id_categoria) -- Vincolo di unicità per combinazione mese e categoria
);