from odoo import models, fields, api

class PosOrder(models.Model):
    _inherit = 'pos.order'

    payment_methods = fields.Char(
        string="Moyens de paiement    ",
        compute="_compute_payment_methods",
        store=True,
    )

    @api.depends('payment_ids.payment_method_id')
    def _compute_payment_methods(self):
        for order in self:
            methods = order.mapped('payment_ids.payment_method_id.name')
            order.payment_methods = ', '.join(methods)