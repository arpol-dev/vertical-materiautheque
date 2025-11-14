from odoo import models, fields, api


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    weight_total = fields.Float(
        string="Poids total",
        compute="_compute_weight_total",
        store=True,
        digits="Stock Weight"
    )

    internal_reference = fields.Char(
        string="Référence interne",
        related="product_id.default_code",
        store=True,
        readonly=True
    )

    @api.depends('quantity', 'product_id.weight')
    def _compute_weight_total(self):
        for quant in self:
            quant.weight_total = (quant.product_id.weight or 0.0) * (quant.quantity or 0.0)