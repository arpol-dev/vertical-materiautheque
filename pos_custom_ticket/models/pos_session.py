from odoo import models


class PosSession(models.Model):
    _inherit = 'pos.session'

    def _get_pos_ui_res_users(self, params):
        user = super()._get_pos_ui_res_users(params)
        partner = self.env['res.partner'].browse(user['partner_id'][0])
        user['email'] = partner.team_id.alias_email if partner.team_id else ''
        return user
