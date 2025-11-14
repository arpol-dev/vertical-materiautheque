from odoo import models


class WizardReceptTrackingReportingXlsx(models.TransientModel):
    _description = "Wizard to export recept tracking in date range."
    _name = 'recept.tracking.reporting.xlsx'
    _inherit = ['abstract.eco_organisme.reporting.xlsx']

    def get_report_action(self):
        return self.env.ref('exports.recept_tracking_reporting_xlsx')
