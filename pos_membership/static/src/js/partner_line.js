import { patch } from "@web/core/utils/patch";
import { formatDate } from "@web/core/l10n/dates";
import { PartnerLine } from "@point_of_sale/app/screens/partner_list/partner_line/partner_line";

patch(PartnerLine.prototype, {
    get membershipDateFormatted() {
        // Les champs date sont convertis en DateTime luxon par le modèle de données du PdV
        const date = this.props.partner?.membership_stop;
        if (!date) {
            return "";
        }
        return typeof date === "string" ? date : formatDate(date);
    },
});
