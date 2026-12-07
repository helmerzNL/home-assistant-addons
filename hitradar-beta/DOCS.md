# HitRadar documentation (beta)

*English first, Nederlands hieronder.*

> **Beta.** The development version of the app, built from its `beta` branch. New features and fixes arrive here first and it can be
> unstable. It has its own data folder and port, so it runs next to the stable app. Do not point it at the data of the stable app: a beta can
> change the database in ways the stable version cannot read.
>
> **Bèta.** De ontwikkelversie van de app, gebouwd vanaf de `beta`-branch. Nieuwe functies en fixes komen hier eerst en het kan onstabiel zijn.
> Hij heeft een eigen data-map en poort, dus hij draait naast de stabiele app. Gebruik de data van de stabiele app niet voor de beta: een beta kan
> de database aanpassen op een manier die de stabiele versie niet kan lezen.

## English

### Install

Add `https://github.com/helmerzNL/home-assistant-addons` to **Settings > Apps >
Install app > Repositories**, then choose **HitRadar** and install it.
Supported devices use amd64 or aarch64. The base image must be downloadable
from GHCR; the wrapper is built locally without installing dependencies.

### HTTPS, setup and AI access

Set **public_origin** to the exact HTTPS origin you will open in the browser:
a hostname, optional port, no path, query or fragment. Configure a reverse
proxy to port **7273** and do not expose this HTTP backend directly to the
internet. Keep the hostname fixed: passkeys and OAuth grants are bound to it.
There is no ingress or automatic Home Assistant login.

With **setup_code** empty, the first start creates a random code in
`/data/hitradar-setup-code`, readable only by root, and logs it once.
Set a custom random code of at least 32 characters if you missed that initial
log. Existing owners do not use the setup code. Do not publish it.

### Sign-in methods

After the setup code, the first owner chooses a sign-in method: a passkey,
a username and password with an authenticator code (TOTP MFA), or OpenID
Connect. Password sign-in always needs the authenticator code. Members use
the 24-hour invitation link and choose a passkey or password with MFA.
**Settings > Passkeys > Account security** manages all methods. Keep at least
one passkey: there are no recovery codes or email reset.

**password_enabled** is only the first-run default for password sign-in;
afterwards the owner's choice in Account security takes precedence.

OIDC needs no add-on options: the setup wizard and Account security can save
the provider, and a saved provider takes precedence over these options. Use
**oidc_issuer**, **oidc_client_id** and optionally **oidc_client_secret** only
as a fallback; set the issuer and client ID together, or leave all three empty.
The issuer is the exact HTTPS issuer URL. An empty secret means a public client
with PKCE. Register `<public_origin>/api/auth/oidc/callback` as redirect URI at
your provider. Changing these options needs a restart of the app. See
[authentication and recovery](https://github.com/helmerzNL/HitRadar/blob/main/docs/authentication.md).

**artist_lookup** enables external artist and track metadata.
**mcp_enabled** supplies the initial read-only MCP setting; the owner's
**Profile > AI apps** setting takes precedence. Assistants connect to
`https://your-hostname/mcp` using their own OAuth consent.
**mcp_origins** is only for additional exact local HTTP-tool origins, separated
by commas, never a wildcard. Public HTTPS assistants need no entry.
**update_check** defaults to off because Home Assistant manages app updates;
turning it on shows release links but never installs or restarts anything.

### Data, updates and recovery

The app runs as UID/GID 10001 and stores its databases, import jobs and ZIP
backups in `/data/hitradar`. The setup code is kept separately in `/data`.
`/data/hitradar/auth.key` encrypts MFA secrets and the saved OIDC provider;
never delete it. Use Home Assistant's cold backup to preserve the whole app,
including accounts and that key, while it is stopped. The ZIP backup in
HitRadar Settings holds chart data only: no accounts, passwords, MFA secrets,
passkeys or provider settings. Keep all backups private.

The first start after an update can take up to 10 minutes on a large library
while HitRadar builds its read models.

The backend health endpoint is `/healthz`; `/api/version` reports the running
version and build. Updates are offered only after the base image is published.
Take a backup before updating. For rollback, restore the complete Home
Assistant app backup with its matching version; older-schema browser ZIPs
must be restored using their matching HitRadar version before upgrading.
Stable and beta are separate apps with separate data and ports; do not share
their databases. Stop from the app page; the shutdown timeout is 60 seconds.

See [HitRadar operations](https://github.com/helmerzNL/HitRadar/blob/main/docs/operations.md)
for chart import limits, proxy settings and database recovery.
Browser ZIP uploads require a reverse proxy that allows a 1 GiB request.

## Nederlands

### Installeren

Voeg `https://github.com/helmerzNL/home-assistant-addons` toe bij
**Instellingen > Apps > App installeren > Repositories**, kies **HitRadar**
en installeer de app. Ondersteund zijn amd64 en aarch64. De basisimage moet
van GHCR kunnen worden opgehaald; de wrapper wordt lokaal gebouwd zonder
dependencies te installeren.

### HTTPS, setup en AI-toegang

Zet **public_origin** op het exacte HTTPS-adres dat je in de browser gebruikt:
een hostnaam, optionele poort, geen pad, query of fragment. Laat een reverse
proxy doorsturen naar poort **7273** en stel de HTTP-backend niet rechtstreeks
bloot aan internet. Houd de hostnaam vast: passkeys en OAuth-toegang zijn
eraan gebonden. Er is geen ingress of automatische Home Assistant-login.

Bij een lege **setup_code** maakt de eerste start een willekeurige code in
`/data/hitradar-setup-code`, alleen leesbaar voor root, en toont die eenmalig
in het log. Stel een eigen willekeurige code van minstens 32 tekens in als
je dat eerste log hebt gemist. Bestaande eigenaren gebruiken de setupcode
niet. Publiceer deze code niet.

### Aanmeldmethoden

Na de setupcode kiest de eerste eigenaar een aanmeldmethode: een
passkey, met gebruikersnaam en wachtwoord plus een code uit een
authenticator-app (TOTP-MFA), of met OpenID Connect. Aanmelden met een
wachtwoord vraagt altijd die code. Leden gebruiken de uitnodigingslink van
24 uur en kiezen een passkey of een wachtwoord met MFA. Je beheert alle
methoden bij **Instellingen > Passkeys > Accountbeveiliging**. Houd minstens
één passkey: er zijn geen herstelcodes of herstel via e-mail.

**password_enabled** is alleen de begininstelling voor aanmelden met een
wachtwoord; daarna gaat de keuze van de eigenaar bij Accountbeveiliging voor.

Voor OIDC zijn geen add-on-opties nodig: de setupwizard en Accountbeveiliging
kunnen de provider opslaan, en een opgeslagen provider gaat voor deze opties.
Gebruik **oidc_issuer**, **oidc_client_id** en eventueel **oidc_client_secret**
alleen als terugvaloptie; vul de issuer en de client-ID samen in, of laat alle
drie leeg. De issuer is het exacte HTTPS-issueradres. Een leeg geheim betekent
een publieke client met PKCE. Registreer `<public_origin>/api/auth/oidc/callback`
als redirect-URI bij je provider. Na het wijzigen van deze opties moet de app
opnieuw starten. Zie
[authenticatie en herstel](https://github.com/helmerzNL/HitRadar/blob/main/docs/authentication.md).

**artist_lookup** schakelt externe artiest- en trackinformatie in.
**mcp_enabled** geeft de begininstelling voor alleen-lezen MCP; de keuze van
de eigenaar bij **Profiel > AI-apps** gaat voor. Assistenten verbinden met
`https://jouw-hostnaam/mcp` via hun eigen OAuth-toestemming.
**mcp_origins** is alleen voor extra exacte origins van lokale HTTP-tools,
kommagescheiden, zonder wildcard. Publieke HTTPS-assistenten hebben geen
extra instelling nodig. **update_check** staat standaard uit omdat Home
Assistant appupdates regelt; inschakelen toont alleen releaselinks.

### Data, updates en herstel

De app draait als UID/GID 10001 en bewaart databases, importbatches en
ZIP-backups in `/data/hitradar`. De setupcode staat apart in `/data`.
`/data/hitradar/auth.key` versleutelt MFA-geheimen en de opgeslagen
OIDC-provider; verwijder die nooit. Gebruik de koude Home Assistant-backup
voor de volledige app, met accounts en die sleutel, terwijl deze gestopt is.
De ZIP-backup in HitRadar Instellingen bevat alleen hitlijstgegevens: geen
accounts, wachtwoorden, MFA-geheimen, passkeys of providerinstellingen.
Bewaar alle backups veilig.

De eerste start na een update kan op een grote bibliotheek tot 10 minuten
duren, terwijl HitRadar zijn leesmodellen opbouwt.

De healthcheck is `/healthz`; `/api/version` toont versie en build. Updates
worden pas aangeboden als de basisimage gepubliceerd is. Maak eerst een
backup. Herstel voor rollback de volledige Home Assistant-appbackup met de
bijbehorende versie; oudere-schema-ZIP's moet je herstellen met de passende
HitRadar-versie voordat je opnieuw bijwerkt. Stabiel en beta hebben eigen
data en poorten; deel hun databases niet. Stop via de app-pagina; de
stoptimeout is 60 seconden.

Zie de [HitRadar-handleiding](https://github.com/helmerzNL/HitRadar/blob/main/docs/operations.md)
voor importlimieten, proxy-instellingen en databaseherstel. De reverse proxy
moet voor browser-ZIP-uploads een verzoek van 1 GiB toestaan.
