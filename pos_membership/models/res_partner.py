# Copyright (C) 2022-Today GRAP (http://www.grap.coop)
# @author Sylvain LE GAL (https://twitter.com/legalsylvain)
# License AGPL-3 - See http://www.gnu.org/licenses/agpl-3.0.html

from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    membership_state_text = fields.Char(
        compute="_compute_membership_state_text",
        help="Technical field used to display the label"
        " of the field 'membership_state' in the"
        " Front End Point of sale UI",
    )

    membership_category_names = fields.Char(
        compute="_compute_membership_category_names",
        help="Technical field used to display the membership"
        " category names for partner in"
        " Front End Point of sale UI",
    )

    @api.depends("membership_state")
    def _compute_membership_state_text(self):
        selection = dict(
            self._fields["membership_state"]._description_selection(self.env)
        )
        for partner in self:
            partner.membership_state_text = selection.get(partner.membership_state)

    @api.depends("membership_category_ids.name")
    def _compute_membership_category_names(self):
        for partner in self:
            partner.membership_category_names = ", ".join(
                partner.membership_category_ids.mapped("name")
            )

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + [
            "membership_state",
            "membership_state_text",
            "membership_stop",
            "membership_category_names",
        ]
