from odoo import models, fields


class ResPartner(models.Model):
    _inherit = 'res.partner'

    trigram = fields.Char('Trigramme', size=3)

    def get_trigram(self):
        if self.trigram:
            return self.trigram

        if self.parent_id:
            return self.parent_id.get_trigram()

        return '   '
