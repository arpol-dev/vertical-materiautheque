from odoo import models


DATE_FORMAT = '%d/%m/%Y'


def format_date(value):
    if not value:
        return ''

    return value.strftime(DATE_FORMAT)


class AbstractEcoOrganismeXlsx(models.AbstractModel):
    _name = "report.exports.eco_organisme_reporting_xlsx.abstract"
    _inherit = "report.report_xlsx.abstract"
    _description = "Sale Report Xlsx"

    def generate_xlsx_report(self, workbook, data, wizard):
        sheet = workbook.add_worksheet("Formulaire")

        header1_format = workbook.add_format({
            'bold': 1,
            'align': 'center',
            'valign': 'vcenter',
            'text_wrap': True,
        })
        header2_format = workbook.add_format({
            'align': 'center',
            'valign': 'vcenter',
            'text_wrap': True,
        })
        cell_format = workbook.add_format({
            'text_wrap': True,
            'valign': 'vcenter',
            'align': 'center',
        })

        sheet.set_column('A:C', 20)
        sheet.set_column('D:D', 40)
        sheet.set_column('E:O', 15)
        sheet.set_row(2, 50)

        # Header 1
        sheet.merge_range('A1:B2', 'INFORMATIONS DECLARATION', header1_format)
        sheet.merge_range(
            'C1:G2', 'INFOMATIONS NATURE DU PMCB', header1_format)
        sheet.merge_range(
            'H1:N2',
            'QUANTIFICATION PMCB ENTRANTS OU SORTANTS SELON METHODOLOGIE '
            'CHOISIE',
            header1_format
        )
        sheet.merge_range('O1:O3', 'Numéro de vente', header1_format)

        # Header 2
        sheet.write_string('A3', 'PERIODE CONCERNEE (1)', header2_format)
        sheet.write_string('B3', 'TYPE DE DECLARATION (2)', header2_format)
        sheet.write_string(
            'C3', 'CATEGORIE / FAMILLE REP PMCB (3)', header2_format)
        sheet.write_string('D3', 'CATEGORIE CERFA PEMD (4)', header2_format)
        sheet.write_string('E3', 'Nom du produit', header2_format)
        sheet.write_string('F3', 'Inerte', header2_format)
        sheet.write_string('G3', 'Kind', header2_format)
        sheet.write_string('H3', 'Provenance (5)', header2_format)
        sheet.write_string('I3', 'Raison sociale fournisseur', header2_format)
        sheet.write_string('J3', 'Siret fournisseur', header2_format)
        sheet.write_string(
            'K3', 'Méthode de quantification choisie (6)', header2_format)
        sheet.write_string('L3', 'Quantité', header2_format)
        sheet.write_string('M3', 'Unités (7)', header2_format)
        sheet.write_string('N3', 'Conversion en poids', header2_format)

        picking_type_code = self.get_picking_type_code()
        domain = [
            ('picking_id.picking_type_id.code', '=', picking_type_code),
            ('picking_id.state', '=', 'done'),
            ('state', '=', 'done'),
        ]
        if wizard.start_date:
            domain.append(('picking_id.date_done', '>=', wizard.start_date))

        if wizard.end_date:
            domain.append(('picking_id.date_done', '<=', wizard.end_date))

        moves = self.env['stock.move'].search(domain, limit=None)
        type_declaration = self.get_type_declaration()

        start_date = format_date(wizard.start_date)
        end_date = format_date(wizard.end_date)
        period = f'{start_date} au {end_date}'
        weight_methods = kinds = None
        for index, move in enumerate(moves):
            if kinds is None:
                kinds = dict(move.product_id.__class__.kind.selection(self))

            if weight_methods is None:
                weight_methods = dict(
                    move.product_id.__class__.weight_method.selection(self))

            sheet.set_row(index + 3, 90)
            sheet.write_string(index + 3, 0, period, cell_format)
            sheet.write_string(index + 3, 1, type_declaration, cell_format)
            sheet.write_string(
                index + 3, 2,
                move.product_id.family and move.product_id.family.name or '',
                cell_format
            )
            sheet.write_string(
                index + 3, 3,
                move.product_id.categ_id.complete_name, cell_format
            )
            sheet.write_string(
                index + 3, 4, move.product_id.name, cell_format)
            sheet.write_string(
                index + 3, 5,
                'Oui' if move.product_id.inert else 'Non', cell_format)

            kind = move.product_id.kind
            sheet.write_string(
                index + 3, 6, kinds[kind] if kind else '', cell_format)
            sheet.write_string(
                index + 3, 7, move.product_id.reuse_origin or '', cell_format)
            sheet.write_string(
                index + 3, 8,
                move.product_id.reuse_partner
                and move.product_id.reuse_partner.name
                or '',
                cell_format
            )
            sheet.write_string(
                index + 3, 9,
                move.product_id.reuse_partner
                and move.product_id.reuse_partner.siret
                or '',
                cell_format
            )
            sheet.write_string(
                index + 3, 10,
                weight_methods[move.product_id.weight_method]
                if move.product_id.weight_method else '',
                cell_format
            )
            sheet.write_number(index + 3, 11, move.product_uom_qty, cell_format)
            sheet.write_string(
                index + 3, 12, move.product_uom.name, cell_format)
            sheet.write_number(
                index + 3, 13,
                move.product_uom_qty * (move.product_id.weight or 1.),
                cell_format)
            sheet.write_string(
                index + 3, 14, move.picking_id.origin or '', cell_format)
