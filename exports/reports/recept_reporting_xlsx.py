from odoo import models


class ReceptXlsx(models.AbstractModel):
    _name = "report.exports.recept_reporting_xlsx"
    _inherit = "report.exports.eco_organisme_reporting_xlsx.abstract"
    _description = "Recept Report Xlsx Eco-Organisme"

    def get_picking_type_code(self):
        return 'incoming'

    def get_type_declaration(self):
        return "quantité entrante"
