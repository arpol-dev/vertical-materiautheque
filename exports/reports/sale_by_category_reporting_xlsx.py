from odoo import _, models
from odoo.exceptions import UserError
from .base import format_date
from itertools import groupby


class SaleByCategoryXlsx(models.AbstractModel):
    _name = "report.exports.sale_by_category_reporting_xlsx"
    _inherit = "report.report_xlsx.abstract"
    _description = "Sale Report Xlsx by category"

    def generate_xlsx_report(self, workbook, data, wizard):
        if 'pos.order.line' not in self.env:
            raise UserError(_(
                "This export reads Point of Sale orders: the Point of Sale "
                "application must be installed."))

        PublicCateg = self.env['product.public.category']
        has_membership_categ = (
            'membership_category_ids' in self.env['res.partner']._fields)
        sheet = workbook.add_worksheet("Formulaire")

        sheet.set_column('A:L', 20)
        sheet.write_string('A1', 'Nom_groupe_compte')
        sheet.write_string('B1', 'Client')
        sheet.write_string('C1', 'N° Vente')
        sheet.write_string('D1', 'Date')
        sheet.write_string('E1', 'Catégorie point de vente')
        sheet.write_string('F1', 'Catégorie ecommerce')
        sheet.write_string('G1', 'Sous catégorie ecommerce')
        sheet.write_string('H1', 'Règlement')
        sheet.write_string('I1', 'Montant Net')
        sheet.write_string('J1', 'Observation Vente')

        domain = [
            ('order_id.state', 'in', ['paid', 'done', 'invoiced']),
        ]
        if wizard.start_date:
            domain.append(('order_id.date_order', '>=', wizard.start_date))

        if wizard.end_date:
            domain.append(('order_id.date_order', '<=', wizard.end_date))

        pols = self.env['pos.order.line'].search(domain, limit=None)
        index = 0
        total = {}
        for key, groups in groupby(
            pols,
            lambda line: (
                line.order_id,
                line.product_id.pos_categ_ids,
                line.product_id.public_categ_ids,
            ),
        ):
            index += 1
            order, categ, public_categs = key
            if len(categ) > 1:
                categ = categ[0]

            parent_categs = ', '.join([
                PublicCateg.browse(int(x.split('/')[0]))[0].name
                for x in public_categs.mapped('parent_path')
            ])
            partner = order.partner_id

            grouped_line = self.env['pos.order.line']
            for group in list(groups):
                grouped_line += group

            sheet.write_string(index, 0, ', '.join(
                partner.membership_category_ids.mapped('name'))
                if has_membership_categ else ''
            )
            sheet.write_string(index, 1, partner.name or '')
            sheet.write_string(index, 2, order.name)
            sheet.write_string(index, 3, format_date(order.date_order))
            sheet.write_string(index, 4, categ.name or '')
            sheet.write_string(index, 5, parent_categs)
            sheet.write_string(
                index, 6, ', '.join(public_categs.mapped('name')))
            sheet.write_string(
                index, 7,
                ', '.join(order.payment_ids.mapped('payment_method_id.name')))
            subtotal = sum(grouped_line.mapped('price_subtotal_incl'))
            sheet.write_number(index, 8, subtotal)

            categ_name = categ.name or ''
            if categ_name not in total:
                total[categ_name] = 0.

            total[categ_name] += subtotal

        index += 2
        sheet.write_string(index, 7, 'TOTAUX')
        for categ, subtotal in total.items():
            index += 1
            sheet.write_string(index, 6, categ)
            sheet.write_number(index, 7, subtotal)
