from odoo import fields, models


class EcoOrganismeReportingXlsx(models.AbstractModel):
    _description = "abstract to export eco organisme."
    _name = 'abstract.eco_organisme.reporting.xlsx'

    start_date = fields.Date()
    end_date = fields.Date()

    def export_reporting_xlsx(self):
        action = self.get_report_action().read()[0]
        action['context'] = {
            'active_ids': self._ids,
        }
        return action
