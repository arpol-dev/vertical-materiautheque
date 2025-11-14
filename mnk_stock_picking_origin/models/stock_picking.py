from odoo import api, fields, models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    mnk_origin = fields.Selection(
        [
            ("Destockage",
            "Destockage"),
            ("Artisan",
            "Artisan"),
            ("Chantier construsction",
            "Chantier construsction"),
            ("Chantier rehabilitation",
            "Chantier rehabilitation"),
            ("Chantier déconsctruction",
            "Chantier déconsctruction"),
            ("Culturelle Film série",
            "Culturelle Film série"),
            ("Culturelle Musée",
            "Culturelle Musée"),
            ("Culturelle événement",
            "Culturelle événement"),
        ],
        string="Provenance",
    )
