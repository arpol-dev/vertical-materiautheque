from odoo import models


class StockMove(models.Model):
    _inherit = 'stock.move'

    def get_weight(self):
        res = []
        unit = self.env.ref('uom.product_uom_categ_unit')
        weight = self.env.ref('uom.product_uom_categ_kgm')
        for move in self:
            if move.weight:
                res.append(move.weight)
            elif move.product_uom.category_id == weight:
                res.append(move.product_uom_qty / move.product_uom.factor)

            elif move.product_uom.category_id == unit:
                quantity = move.product_uom_qty / move.product_uom.factor
                res.append(quantity * move.product_id.weight)
            else:
                quantity = move.product_uom_qty
                res.append(quantity * move.product_id.weight)

        return round(sum(res), 2)
