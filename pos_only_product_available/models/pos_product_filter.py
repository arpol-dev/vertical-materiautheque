from odoo import models


class PosConfig(models.Model):
    _inherit = 'pos.config'
    
    def _get_available_product_domain(self):
        domain = super()._get_available_product_domain()
        domain += ['|', ('type', '!=', 'product'), ('qty_available', '>', 0)]
        return domain
    