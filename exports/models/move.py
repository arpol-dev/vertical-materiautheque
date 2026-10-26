from odoo import models


class StockMove(models.Model):
    _inherit = 'stock.move'

    def get_weight(self):
        """Weight (kg) of the moves.

        19.0: UoM categories are gone, units are now related through
        relative_uom_id; _has_common_reference() tells whether two units can be
        converted into each other. The move weight field only exists when
        stock_delivery is installed.
        """
        res = []
        kg = self.env.ref('uom.product_uom_kgm')
        unit = self.env.ref('uom.product_uom_unit')
        has_move_weight = 'weight' in self._fields
        for move in self:
            uom = move.product_uom
            if has_move_weight and move.weight:
                res.append(move.weight)
            elif uom._has_common_reference(kg):
                res.append(uom._compute_quantity(move.product_uom_qty, kg))
            elif uom._has_common_reference(unit):
                quantity = uom._compute_quantity(move.product_uom_qty, unit)
                res.append(quantity * move.product_id.weight)
            else:
                res.append(move.product_uom_qty * move.product_id.weight)

        return round(sum(res), 2)
