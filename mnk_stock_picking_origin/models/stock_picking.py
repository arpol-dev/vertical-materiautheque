from odoo import api, fields, models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    mnk_origin = fields.Selection(
        [
            ("Destockage", "Destockage"),
            ("Artisan", "Artisan"),
            ("Chantier construsction", "Chantier construction"),
            ("Chantier rehabilitation", "Chantier réhabilitation"),
            ("Chantier déconsctruction", "Chantier déconstruction"),
            ("Culturelle Film série", "Culturelle Film série"),
            ("Culturelle Musée", "Culturelle Musée"),
            ("Culturelle événement", "Culturelle événement"),
            ("Invendu distributeur", "Invendu distributeur"),
            ("Chute de production", "Chute de production"),
            ("Emballage", "Emballage"),
            ("Fin de chantier", "Fin de chantier"),
            ("Collectivités", "Collectivités"),
            ("Professionnels", "Professionnels"),
            ("Particuliers", "Particuliers"),
        ],
        string="Provenance",
    )
