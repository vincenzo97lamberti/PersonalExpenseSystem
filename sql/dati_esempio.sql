-- Inserimento categorie di esempio
INSERT OR IGNORE INTO categorie (id, nome) VALUES 
    (1, 'Alimentari'),
    (2, 'Trasporti'),
    (3, 'Svago'),
    (4, 'Bollette');

-- Inserimento budget mensili di esempio
INSERT OR IGNORE INTO budget (id, mese, id_categoria, importo) VALUES 
    (1, '2025-01', 1, 300.00),
    (2, '2025-01', 2, 150.00),
    (3, '2025-01', 3, 100.00);

-- Inserimento spese di esempio
INSERT OR IGNORE INTO spese (id, data, importo, id_categoria, descrizione) VALUES 
    (1, '2025-01-10', 45.50, 1, 'Spesa settimanale'),
    (2, '2025-01-15', 25.00, 1, 'Pranzo'),
    (3, '2025-01-18', 260.00, 1, 'Cena e dispensa'),
    (4, '2025-01-20', 40.00, 2, 'Abbonamento bus'),
    (5, '2025-01-22', 18.00, 3, NULL);