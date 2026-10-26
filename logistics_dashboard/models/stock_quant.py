from odoo import api, fields, models


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    # 17.0 computed this on stock.valuation.layer, which is gone in 19.0: the
    # warehouse dashboard is now built on stock.quant (see core field "value").
    sale_value = fields.Monetary(
        string='Total Sales Value',
        compute='_compute_sale_value',
        store=True,
        groups='stock.group_stock_manager',
    )

    @api.depends('quantity', 'product_id.lst_price')
    def _compute_sale_value(self):
        for quant in self:
            quant.sale_value = quant.quantity * quant.product_id.lst_price
