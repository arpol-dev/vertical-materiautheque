/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { formatDate, parseDate } from "@web/core/l10n/dates";
import { PartnerLine } from "@point_of_sale/app/screens/partner_list/partner_line/partner_line";

patch(PartnerLine.prototype, {
    get membershipDateFormatted() {
        const rawDate = this.props.partner?.membership_stop;
        if (rawDate) {
            const dt = parseDate(rawDate);
            return dt.isValid ? formatDate(dt) : rawDate
        }
        return "";
    },
}, );