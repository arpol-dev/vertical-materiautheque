from odoo import api, fields, models
from odoo.exceptions import ValidationError


class WasteTypology(models.Model):
    _name = "waste_typology"
    _description = "Waste Typology"

    name = fields.Char(string="Nom")


class Family(models.Model):
    _name = "family"
    _description = "Famille REP"

    name = fields.Char(string="Nom")
    parent_id = fields.Many2one("family", string="Parent")


class ProductTemplate(models.Model):
    _inherit = "product.template"

    kind = fields.Selection(
        [
            ("reemploi", "Réemploi"),
            ("neuf", "Neuf"),
            ("surplus_rebus", "surplus / rebus")
        ],
        string="Kind",
    )
    waste_typology = fields.Many2one('waste_typology', string="Typo déchet")
    inert = fields.Boolean(string="Inerte")
    made_of = fields.Selection(
        [
            ("mono", "mono mtx"),
            ("multi_sep", "multi mtx séparable"),
            ("multi_not_sep", "multi mtx non séparable"),
        ],
        string="Constitution",
    )
    family = fields.Many2one('family', string="Famille REP")

    estimated_age = fields.Selection(
        [
            ("-2", "- 2 ans"),
            ("2_10", "2 à 10 ans"),
            ("10_50", "10 à 50 ans"),
            ("50+", "plus de 50 ans"),
        ],
        string="Age estimé",
    )
    qualification = fields.Selection(
        [
            ("neuf", "Neuf"),
            ("bon", "Bon"),
            ("moyen", "Moyen"),
            ("mauvais", "Mauvais"),
        ],
        string="État",
    )

    reuse_origin = fields.Selection(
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
    reuse_partner = fields.Many2one('res.partner', string="Contact")

    weight_method = fields.Selection(
        [
            ("real", "Pesée réelle"),
            ("abaque", "Estimation abaque"),
        ],
        string="Méthode de pesée",
    )
