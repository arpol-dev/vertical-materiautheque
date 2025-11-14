from odoo import models, fields, api

class StockValuationLayer(models.Model):
    _inherit = 'stock.valuation.layer'

    sale_value = fields.Monetary(
        string='Total Sales Value',
        compute="_compute_sale_value",
        store=True,
    )

    @api.depends("quantity", "product_id.lst_price")
    def _compute_sale_value(self):
        for record in self:
            if record.product_id:
                record.sale_value = record.quantity * record.product_id.lst_price
            else:
                record.sale_value = 0.0