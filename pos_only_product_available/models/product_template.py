from odoo import api, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    @api.model
    def _pos_available_stock_domain(self):
        # Produits non stockés (services, consommables, combos) toujours visibles
        return ['|', ('is_storable', '=', False), ('qty_available', '>', 0)]

    @api.model
    def _load_pos_data_domain(self, data, config):
        return super()._load_pos_data_domain(data, config) + self._pos_available_stock_domain()
