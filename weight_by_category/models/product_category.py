from odoo import models, fields

class ProductCategory(models.Model):
    _inherit = "product.category"

    total_weight = fields.Float(
        string="Poids total",
        compute="_compute_total_weight",
        store=False,
        digits=(16, 2),
    )

    def _compute_total_weight(self):
        for category in self:
            total = 0.0
            templates = self.env['product.template'].search([('categ_id', '=', category.id)])
            for template in templates:
                weight = template.weight or 0.0
                products = self.env['product.product'].search([('product_tmpl_id', '=', template.id)])
                for product in products:
                    qty = product.qty_available or 0.0
                    total += qty * weight
            category.total_weight = total