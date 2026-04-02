from odoo import models
from odoo.exceptions import UserError


class AccountMove(models.Model):
    _inherit = 'account.move'

    def button_draft(self):
        for move in self:
            if move.state == 'posted' and move.is_invoice(include_receipts=True):
                raise UserError("Il est interdit de remettre en brouillon une facture validée.")

        return super(AccountMove, self).button_draft()

    def write(self, vals):
        if 'invoice_date' in vals:
            for move in self:
                if move.state == 'posted' and move.is_invoice():
                    raise UserError("La date d'une facture validée ne peut pas être modifiée.")

        return super(AccountMove, self).write(vals)
