# HitRadar (beta)

*English first, Nederlands hieronder.*

> **Beta.** The development version of the app, built from its `beta` branch. New features and fixes arrive here first and it can be
> unstable. It has its own data folder and port, so it runs next to the stable app. Do not point it at the data of the stable app: a beta can
> change the database in ways the stable version cannot read.
>
> **Bèta.** De ontwikkelversie van de app, gebouwd vanaf de `beta`-branch. Nieuwe functies en fixes komen hier eerst en het kan onstabiel zijn.
> Hij heeft een eigen data-map en poort, dus hij draait naast de stabiele app. Gebruik de data van de stabiele app niet voor de beta: een beta kan
> de database aanpassen op een manier die de stabiele versie niet kan lezen.

## English

Collect, search and analyze music charts in your own library. Import files or
Top 2000, Top 40 and Billboard Hot 100 archives; explore tracks, artists and
saved analyses. The app supports six languages and optional read-only MCP.

### Quick start

1. Choose **HitRadar (beta)**, install it, and set **public_origin** to your own HTTPS
   origin with a hostname, such as `https://hitradar.example.com`.
2. Point your HTTPS reverse proxy at the HTTP backend on port **7273**.
   Passkeys need this HTTPS hostname; an IP address or Home Assistant ingress
   cannot replace it. The **Open web UI** button opens only the backend.
3. Start the app. With **setup_code** empty, a random first-owner code is made
   once and shown in the **Log** tab. You can instead set your own random code
   of at least 32 characters before starting.
4. Open your configured HTTPS address, use the code and choose how to sign in:
   a passkey, username and password with an authenticator code, or OpenID
   Connect.

SQLite databases, import jobs and ZIP backups are in the app's private data
folder. Home Assistant stops the app for a consistent backup. The Supervisor
builds a small startup wrapper on the already-published HitRadar image;
it installs no extra packages. The web server runs as UID/GID 10001.

## Nederlands

Verzamel, doorzoek en analyseer muziekhitlijsten in je eigen bibliotheek.
Importeer bestanden of Top 2000-, Top 40- en Billboard Hot 100-archieven en
bekijk tracks, artiesten en opgeslagen analyses. De app ondersteunt zes
talen en optionele alleen-lezen MCP-toegang.

### Snel starten

1. Kies **HitRadar (beta)**, installeer de app en zet **public_origin** op je eigen
   HTTPS-adres met hostnaam, bijvoorbeeld `https://hitradar.example.com`.
2. Laat je HTTPS-reverse-proxy doorsturen naar de HTTP-backend op poort **7273**.
   Passkeys hebben deze HTTPS-hostnaam nodig; een IP-adres of Home Assistant
   ingress is geen vervanging. **Open web UI** opent alleen de backend.
3. Start de app. Met een lege **setup_code** wordt eenmalig een willekeurige
   eerste-eigenaarcode gemaakt en in het **Log** getoond. Je kunt voor de
   start ook een eigen willekeurige code van minstens 32 tekens instellen.
4. Open je ingestelde HTTPS-adres, gebruik de code en kies een aanmeldmethode:
   een passkey, gebruikersnaam en wachtwoord met een authenticator-code, of
   OpenID Connect.

SQLite-databases, importbatches en ZIP-backups staan in de eigen data-map.
Home Assistant stopt de app voor een consistente backup. De Supervisor bouwt
een kleine startwrapper op de al gepubliceerde HitRadar-image, zonder extra
packages te installeren. De webserver draait als UID/GID 10001.
