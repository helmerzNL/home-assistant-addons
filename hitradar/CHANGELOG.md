# Changelog

## 1.3.6

- Updated to version 1.3.6 of the app. / Bijgewerkt naar versie 1.3.6 van de app.
  https://github.com/helmerzNL/HitRadar/releases/tag/v1.3.6

## 1.3.2

- Updated to version 1.3.2 of the app. / Bijgewerkt naar versie 1.3.2 van de app.
  https://github.com/helmerzNL/HitRadar/releases/tag/v1.3.2
- New options for the sign-in methods of HitRadar 1.1: `password_enabled`
  (username and password with authenticator MFA, first-run default) and an
  optional OIDC fallback (`oidc_issuer`, `oidc_client_id`,
  `oidc_client_secret`). The setup wizard and Account security can also save
  the OIDC provider; a saved provider takes precedence.
- Nieuwe opties voor de aanmeldmethoden van HitRadar 1.1: `password_enabled`
  (gebruikersnaam en wachtwoord met authenticator-MFA, begininstelling) en een
  optionele OIDC-terugvaloptie (`oidc_issuer`, `oidc_client_id`,
  `oidc_client_secret`). De setupwizard en Accountbeveiliging kunnen de
  OIDC-provider ook opslaan; een opgeslagen provider gaat voor.
- App ZIP backups now hold chart data only; Home Assistant's backup keeps the
  accounts and `auth.key`. / ZIP-backups van de app bevatten nu alleen
  hitlijstgegevens; de Home Assistant-backup bewaart de accounts en `auth.key`.

## 1.0.0

- First Home Assistant package of HitRadar's stable release, with private
  data, passkey setup and optional read-only MCP.
- Eerste Home Assistant-verpakking van HitRadar's stabiele release, met
  eigen data, passkey-setup en optionele alleen-lezen MCP-toegang.
- Dutch and English app release notes / Nederlandse en Engelse releasenotes:
  https://github.com/helmerzNL/HitRadar/releases/tag/v1.0.0
