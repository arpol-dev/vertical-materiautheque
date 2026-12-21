from odoo import api, fields, models


class PosOrder(models.Model):
    _inherit = 'pos.order'

    payment_methods = fields.Char(
        string="Payment Methods",
        compute="_compute_payment_methods",
        store=True,
    )

    @api.depends('payment_ids.payment_method_id')
    def _compute_payment_methods(self):
        for order in self:
            order.payment_methods = ', '.join(order.payment_ids.payment_method_id.mapped('name'))
