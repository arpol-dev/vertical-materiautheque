from odoo import api, fields, models


class ResUsers(models.Model):
    _inherit = 'res.users'

    pos_receipt_email = fields.Char(
        compute='_compute_pos_receipt_email',
        help="Email printed on the PoS receipt instead of the company email: "
             "alias of the user's sales team (requires CRM).",
    )

    # team_id n'existe plus sur res.partner depuis la 18.0 : on passe par
    # l'équipe commerciale de l'utilisateur (sale_team_id).
    @api.depends('sale_team_id')
    def _compute_pos_receipt_email(self):
        for user in self:
            team = user.sudo().sale_team_id
            # alias_email n'est ajouté à crm.team que par le module crm
            user.pos_receipt_email = (
                team.alias_email if team and 'alias_email' in team._fields else False
            )

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ['pos_receipt_email']
