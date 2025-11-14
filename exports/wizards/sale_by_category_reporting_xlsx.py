from odoo import models


class WizardSaleByCategoryReportingXlsx(models.TransientModel):
    _description = "Wizard to export sale by category and date range."
    _name = 'sale.by.category.reporting.xlsx'
    _inherit = ['abstract.eco_organisme.reporting.xlsx']

    def get_report_action(self):
        return self.env.ref('exports.sale_by_category_reporting_xlsx')
