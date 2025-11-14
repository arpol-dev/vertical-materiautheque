from odoo import models
from .base import format_date
from itertools import groupby, chain


FIRST_CATEG_COLUMN = ord('G')


def number_to_column(number):
    if number > 90:
        return f'A{chr(number - 26)}'
    return chr(number)


class ReceptXlsx(models.AbstractModel):
    _name = "report.exports.recept_tracking_reporting_xlsx"
    _inherit = "report.report_xlsx.abstract"
    _description = "Recept tracking Report Xlsx"

    def set_header(self, sheet):
        sheet.set_column('A:AC', 30)
        sheet.write_string('A1', 'NUMERO RECEPISSE COLLECTE')
        sheet.write_string('B1', 'DATE')
        sheet.write_string('C1', 'STRUCTURE')
        sheet.write_string('D1', 'ADRESSE DE LA COLLECTE')
        sheet.write_string('E1', 'NOMBRE DE ROTATIONS')
        sheet.write_string('F1', 'DEPOT OU COLLECTE')

        next_char = FIRST_CATEG_COLUMN
        categs = self.env['product.public.category'].search(
            [('parent_id', '=', False)], order='id')
        for categ in categs:
            sheet.write_string(f'{number_to_column(next_char)}1', categ.name)
            next_char += 1

        sheet.write_string(
            f'{number_to_column(next_char + 0)}1', 'MOBILIER DEA')
        sheet.write_string(f'{number_to_column(next_char + 1)}1', 'REP PMCB')
        sheet.write_string(f'{number_to_column(next_char + 2)}1', 'INERTES')
        sheet.write_string(f'{number_to_column(next_char + 3)}1', 'REEMPLOI')
        sheet.write_string(
            f'{number_to_column(next_char + 4)}1', 'SURPLUS NEUF CHUTES')
        sheet.write_string(f'{number_to_column(next_char + 5)}1', 'TOTAL')
        return next_char

    def get_count_per_category(self, pickings):
        res = {}
        Categ = self.env['product.public.category']
        categs = Categ.search([('parent_id', '=', False)], order='id')
        weight_category = {categ.id: 0 for categ in categs}
        for move in pickings.mapped('move_ids'):
            if not move.product_id.category_for_export:
                continue

            categ_id = move.product_id.category_for_export
            weight_category[categ_id.id] += move.get_weight()

        for index, categ in enumerate(categs):
            res[index] = weight_category[categ.id]

        return res

    def have_famille(self, pickings, family):
        domain = [
            ('picking_id', 'in', pickings.ids),
            '|',
            ('product_id.family', '=', family.id),
            ('product_id.family', 'child_of', family.ids),
        ]
        if self.env['stock.move'].search_count(domain):
            return 'Oui'

        return 'Non'

    def have_famille_rep_dea(self, pickings):
        family = self.env.ref('reuse_product.family_familles-rep-dea')
        return self.have_famille(pickings, family)

    def have_famille_rep_pmcb(self, pickings):
        family = self.env.ref('reuse_product.family_familles-rep-pmcb')
        return self.have_famille(pickings, family)

    def get_inertes(self, pickings):
        return sum([
            move.get_weight()
            for picking in pickings
            for move in picking.move_ids
            if move.product_id.inert is True
        ])

    def get_masse_for_kind(self, pickings, kind):
        moves = self.env['stock.move']
        for picking in pickings:
            for move in picking.move_ids:
                if move.product_id.kind == kind:
                    moves += move

        return moves.get_weight()

    def get_masse_for_neuf(self, pickings):
        return self.get_masse_for_kind(pickings, 'neuf')

    def get_masse_for_reemploi(self, pickings):
        return self.get_masse_for_kind(pickings, 'reemploi')

    def generate_xlsx_report(self, workbook, data, wizard):
        domain = [
            ('picking_type_id.code', '=', 'incoming'),
            ('state', '=', 'done'),
        ]
        if wizard.start_date:
            domain.append(('date_done', '>=', wizard.start_date))

        if wizard.end_date:
            domain.append(('date_done', '<=', wizard.end_date))

        sheets = {}

        def get_worksheet(year):
            if year not in sheets:
                sheet = workbook.add_worksheet(str(year))
                ending_columns_start = self.set_header(sheet)
                sheets[year] = [
                    sheet,
                    0,  # index de départ
                    ending_columns_start,
                ]

            res = sheets[year]
            res[1] += 1
            return res

        pickings = self.env['stock.picking'].search(
            domain, limit=None, order='date_done')

        for key, groups in groupby(
            pickings,
            lambda p: (
                p.date_done.date(),
                p.partner_id,
                p.picking_type_id,
            ),
        ):
            date_done, partner, picking_type = key
            grouped_picking = self.env['stock.picking']
            for group in list(groups):
                grouped_picking += group

            sheet, index, ending_columns_start = get_worksheet(date_done.year)

            sheet.write_string(
                index, 0,
                ', '.join([picking.name for picking in grouped_picking]))
            sheet.write_string(index, 1, format_date(date_done))

            sheet.write_string(
                index, 2,
                (partner.parent_name or partner.name) if partner else '')
            sheet.write_string(index, 3, partner.contact_address_inline or '')

            sheet.write_number(index, 4, len(grouped_picking))
            sheet.write_string(index, 5, picking_type.name)

            count_per_category = self.get_count_per_category(grouped_picking)
            for column, count in count_per_category.items():
                sheet.write_number(index, 6 + column, count)

            column_rep_dea = ending_columns_start - FIRST_CATEG_COLUMN + 6
            sheet.write_string(
                index, column_rep_dea,
                self.have_famille_rep_dea(grouped_picking))
            sheet.write_string(
                index, column_rep_dea + 1,
                self.have_famille_rep_pmcb(grouped_picking))

            sheet.write_number(
                index, column_rep_dea + 2,
                self.get_inertes(grouped_picking))

            sheet.write_number(
                index, column_rep_dea + 3,
                self.get_masse_for_reemploi(grouped_picking))
            sheet.write_number(
                index, column_rep_dea + 4,
                self.get_masse_for_neuf(grouped_picking))

            c_remploi = number_to_column(ending_columns_start + 3)
            c_neuf = number_to_column(ending_columns_start + 4)
            column = number_to_column(ending_columns_start + 5)
            sheet.write_formula(
                f'{column}{index + 1}',
                '{' + f'=SUM({c_remploi}{index + 1}:{c_neuf}{index + 1})' + '}'
            )

        for year in sheets:
            sheet, index, ending_columns_start = get_worksheet(year)
            for column_number in chain(
                range(FIRST_CATEG_COLUMN, ending_columns_start),
                range(ending_columns_start + 2, ending_columns_start + 6)
            ):
                column = number_to_column(column_number)
                sheet.write_formula(
                    f'{column}{index + 1}',
                    '{' + f'=SUM({column}2:{column}{index})' + '}',
                )
