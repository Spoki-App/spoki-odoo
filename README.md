# spoki-odoo

Odoo module for the Spoki WhatsApp Chat & Voice integration.

[`spoki_whatsapp/`](spoki_whatsapp/) adds a **WhatsApp** tab with the Spoki chat and a **Start chat** button on the contact
(`res.partner`) form. An administrator pastes the webhook URL from Spoki (Integrations > Odoo) once in **Spoki > Setup**.

- **No code:** only fields, server actions and views (no Python, no JavaScript), so Odoo counts no custom code for it. Installs
  on Odoo Online, Odoo.sh and on-premise, Community and Enterprise.
- **Target Odoo:** 17.0, 18.0, 19.0 and 20.0.
- **Backend contract:** `/odoo/v1/light/` on spoki-be (`integrations/odoo/services/light.py`).

## Branches

One branch per Odoo version, as the Odoo Apps Store requires: `20.0`, `19.0`, `18.0`, `17.0`. Keep a single module in
the repo: every module folder becomes its own app on the Odoo Apps Store.

## Layout

```
spoki_whatsapp/
├── __manifest__.py
├── data/fields.xml               # x_ fields on res.partner for the chat request
├── data/actions.xml              # server actions: webhook call, Start chat, Spoki > Setup
├── views/                        # WhatsApp tab on the contact form + Spoki menu
└── static/description/           # Apps Store page: icon, index.html, screenshots
```

## Build

```bash
./scripts/build.sh
```

Writes `out/spoki_whatsapp-<version>.zip`, importable from **Apps > Import Module** (developer mode). Customers get the same
zip from the **Download** button on the Odoo Apps Store page.

## Release

1. Bump `version` in `__manifest__.py`. Keep it short (`1.0.1`): Odoo Online rejects a version prefixed with another series.
2. Port the change to `20.0`, `18.0` and `17.0`. Keep the per-branch difference: the Start chat button uses `fw-bold`
   on 17.0 (`fw-semibold` does not exist in its Bootstrap).
3. Click **Scan** on the repository at apps.odoo.com/apps/dashboard/repos (daily scan is off), then bump
   `SPOKI_ODOO_VERSION` / `SPOKI_ODOO_RELEASE_DATE` in spoki-fe `OdooIntegrationDetails.tsx`. The install button links to
   the store listing, so there is no zip to upload.

## Gotchas

- Inherited views cannot carry `group_ids`; put `groups` on the element instead.
