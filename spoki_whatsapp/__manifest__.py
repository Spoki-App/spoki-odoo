{
    "name": "Spoki - WhatsApp Chat & Voice",
    "version": "2.0.1",
    "summary": "Chat with your contacts on WhatsApp from Odoo, with no custom code.",
    "description": """
Spoki for Odoo
==============

Adds a WhatsApp tab with the Spoki chat and a Start chat button on the contact form.

The module contains no code: only fields, server actions and views. Import it
with Apps > Import Module, then paste your webhook URL from Spoki in Spoki > Setup.
""",
    "author": "Spoki",
    "website": "https://spoki.com",
    "category": "Sales/CRM",
    "license": "LGPL-3",
    "depends": ["base", "contacts"],
    "data": [
        "data/cleanup.xml",
        "data/fields.xml",
        "data/actions.xml",
        "views/res_partner_views.xml",
        "views/menus.xml",
    ],
    "images": ["static/description/light_hero.jpg"],
    "application": False,
    "installable": True,
    "auto_install": False,
}
