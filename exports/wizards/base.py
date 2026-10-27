from odoo import fields, models


class EcoOrganismeReportingXlsx(models.AbstractModel):
    _description = "abstract to export eco organisme."
    _name = 'abstract.eco_organisme.reporting.xlsx'

    start_date = fields.Date()
    end_date = fields.Date()

    def export_reporting_xlsx(self):
        # config=False: XLSX exports do not depend on the company document layout
        return self.get_report_action().report_action(self, config=False)
