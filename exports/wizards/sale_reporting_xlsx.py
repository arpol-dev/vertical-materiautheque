from odoo import models


class WizardSaleReportingXlsx(models.TransientModel):
    _description = "Wizard to export sale in date range."
    _name = 'sale.reporting.xlsx'
    _inherit = ['abstract.eco_organisme.reporting.xlsx']

    def get_report_action(self):
        return self.env.ref('exports.sale_reporting_xlsx')
