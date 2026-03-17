from odoo import models


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    def button_validate(self):
        res = super(StockPicking, self).button_validate()
        for picking in self:
            if (
                picking.state == 'done'
                and picking.picking_type_code == 'incoming'
            ):
                products = picking.mapped('move_ids').mapped('product_id')
                products.compute_internal_code(picking.partner_id)

        return res
