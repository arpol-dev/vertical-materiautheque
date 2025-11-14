from odoo import models


class SaleXlsx(models.AbstractModel):
    _name = "report.exports.sale_reporting_xlsx"
    _inherit = "report.exports.eco_organisme_reporting_xlsx.abstract"
    _description = "Sale Report Xlsx Eco-Organisme"

    def get_picking_type_code(self):
        return 'outgoing'

    def get_type_declaration(self):
        return "quantité sortante"
