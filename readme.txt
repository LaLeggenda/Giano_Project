GIANO Project

User Management System – Python

Giano è un progetto Python in fase di sviluppo, nato con l'obiettivo di realizzare un sistema di gestione utenti con autenticazione, registrazione e controllo degli accessi basato sui ruoli.

Il progetto è attualmente nella fase iniziale di sviluppo: sono state implementate le funzionalità principali di gestione utenti, registrazione e login.

1. Stato attuale del progetto
Funzionalità implementate
Creazione della classe User.
Gestione delle informazioni anagrafiche degli utenti.
Identificativo univoco tramite UUID.
Gestione dei ruoli utente.
Gestione dello stato di attivazione dell'account.
Generazione automatica della data di registrazione.
Database utenti in memoria.
Ricerca utenti tramite username.
Ricerca utenti tramite email.
Verifica dell'esistenza di un utente.
Recupero di tutti gli utenti registrati.
Registrazione di nuovi utenti.
Controllo username duplicati.
Controllo email duplicata.
Hashing delle password tramite pwdlib.
Verifica delle password durante il login.
Controllo account attivo.
Controllo autorizzazione tramite ruolo.
Test manuali delle principali funzionalità.
2. Struttura del progetto

La struttura attuale è organizzata in questo modo:

text
Giano_Project/
│
├── Login/
│   ├── database.py
│   ├── login.py
│   └── registration.py
│
├── core/
│   ├── customer.py
│   ├── password_hasher.py
│   └── user.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md

Descrizione dei moduli

core/user.py

Contiene la classe User, che rappresenta un utente del sistema.

Gli attributi gestiti comprendono:

userid
username
email
password_hash
first_name
last_name
role
is_active
created_at

Sono inoltre presenti metodi per ottenere il nome completo e gestire le caratteristiche dell'utente.

core/customer.py

Modulo dedicato alla gestione della tipologia Customer.

core/password_hasher.py

Gestisce l'hashing e la verifica delle password attraverso pwdlib.

Implementazione attuale:

python
from pwdlib import PasswordHash

password_hasher = PasswordHash.recommended()


Login/database.py

Contiene la classe DatabaseUsers, che gestisce gli utenti attraverso una struttura dati in memoria.

Funzionalità:

add_user()
search_user()
search_email()
user_exists()
get_all_users()

Login/registration.py

Implementa la funzione:

python
register_user(
    username,
    email,
    password,
    first_name,
    last_name,
    database
)


La registrazione:

Verifica che lo username non sia già utilizzato.
Verifica che l'email non sia già registrata.
Genera un UUID.
Genera l'hash della password.
Assegna il ruolo iniziale Customer.
Imposta l'account come attivo.
Registra la data di creazione in UTC.
Salva l'utente nel database.

Login/login.py

Implementa la funzione:

python
login_user(username, password, database)


Il login verifica:

Esistenza dell'utente.
Correttezza della password.
Stato di attivazione dell'account.
Autorizzazione del ruolo.

I ruoli attualmente autorizzati sono:

Administrator
Customer

La funzione restituisce l'utente e un messaggio descrittivo dell'esito.

3. Test implementati

Attualmente i test sono eseguiti manualmente attraverso main.py.

Sono stati verificati i seguenti scenari:

Registrazione
Registrazione corretta.
Username già registrato.
Email già registrata.
Login
Login corretto.
Password errata.
Username inesistente.
Account disattivato.
Database
Inserimento utenti.
Ricerca utenti.
Verifica esistenza utente.
Recupero di tutti gli utenti.
4. Utenti di prova

Durante i test viene creato un amministratore iniziale:

Campo	Valore
Username	mario.rossi
Email	mario@email.com
Ruolo	Administrator
Stato	Active

Viene inoltre testata la registrazione di un utente Customer:

Campo	Valore
Username	mario.verdi
Email	mario.verdi@email.com
Ruolo	Customer
Stato	Active

Questi dati sono esclusivamente dimostrativi e non devono essere utilizzati in produzione.

5. Dipendenze

Le dipendenze Python sono raccolte nel file requirements.txt.

Per installarle:

bash
pip install -r requirements.txt


Per avviare il progetto:

bash
python main.py


Il progetto è stato sviluppato utilizzando Python 3.11.

6. Git e GitHub

Il progetto è stato inizializzato con Git ed è stato pubblicato su GitHub.

Repository:

https://github.com/LaLeggenda/Giano_Project

Il repository è privato.

È stato configurato un file .gitignore per escludere:

Ambienti virtuali.
Cartelle __pycache__.
File temporanei Python.
File di configurazione IDE.
File contenenti variabili d'ambiente.
Cartelle di installazione delle dipendenze.

Il codice sorgente viene versionato senza includere l'ambiente virtuale.

7. Prossimi sviluppi

Le seguenti attività sono ancora da realizzare o verificare.

Priorità 1 – Qualità del codice
Creare una cartella tests/.
Introdurre pytest.
Separare i test dal file main.py.
Migliorare la gestione delle eccezioni.
Verificare tutti i metodi delle classi.
Priorità 2 – Database
Sostituire il database in memoria con un database persistente.
Valutare SQLite come prima implementazione.
Introdurre eventualmente SQLAlchemy.
Garantire l'unicità di username ed email anche a livello database.
Priorità 3 – Sicurezza
Verificare la robustezza delle password.
Introdurre validazione di username ed email.
Migliorare la gestione dei messaggi di autenticazione.
Approfondire la gestione delle autorizzazioni.
Evitare credenziali dimostrative nel codice definitivo.
Priorità 4 – Architettura
Separare ulteriormente logica applicativa e persistenza.
Migliorare la gestione dei ruoli.
Introdurre servizi dedicati.
Preparare il progetto per una futura API.
Priorità 5 – Evoluzione applicativa
Implementare recupero password.
Implementare modifica dei dati utente.
Implementare eliminazione utenti.
Implementare gestione amministratori.
Valutare un'interfaccia API con FastAPI.
8. Note per lo sviluppo futuro

Il progetto è in fase di apprendimento e sviluppo incrementale.

È importante mantenere una struttura modulare, con responsabilità ben separate:

core: entità e componenti fondamentali.
Login: autenticazione e registrazione.
tests: test automatici.
database: futura gestione della persistenza.

Ogni nuova funzionalità dovrà essere accompagnata dai relativi test.

9. Contesto di sviluppo – Punto di ripartenza

Quando si riprende lo sviluppo, considerare quanto segue:

Il sistema di registrazione e login è già implementato.
La classe User è già presente.
Il database è attualmente in memoria e non persistente.
Le password vengono gestite tramite pwdlib.
Il ruolo predefinito per i nuovi utenti è Customer.
Administrator e Customer sono i ruoli autorizzati al login.
I test sono ancora concentrati in main.py.
Il repository GitHub è già stato creato e il codice iniziale è stato pushato.

Prossimo obiettivo consigliato: introdurre pytest e spostare i test manuali in una struttura di test automatizzata, mantenendo main.py come semplice punto di ingresso per le dimostrazioni.

Questo documento rappresenta il punto di partenza per le successive iterazioni di Giano.