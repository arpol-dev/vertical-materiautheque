from odoo import models


class WizardReceptReportingXlsx(models.TransientModel):
    _description = "Wizard to export sale in date range."
    _name = 'recept.reporting.xlsx'
    _inherit = ['abstract.eco_organisme.reporting.xlsx']

    def get_report_action(self):
        return self.env.ref('exports.recept_reporting_xlsx')
