from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    category_for_export = fields.Many2one(
        'product.public.category',
        string="Categorie utilisée pour l'export",
        domain=[('parent_id', '=', False)]
    )
