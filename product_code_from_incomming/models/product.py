from odoo import models


class ProductProduct(models.Model):
    _inherit = 'product.product'

    def compute_internal_code(self, partner):
        for product in self:
            seq = self.env['ir.sequence'].next_by_code(
                'product.template.internal')
            seq = seq.replace('TRIGRAM', partner.get_trigram())
            product.default_code = seq
