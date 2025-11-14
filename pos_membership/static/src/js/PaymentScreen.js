/** @odoo-module */

import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
import { patch } from "@web/core/utils/patch";
import { _t } from "@web/core/l10n/translation";
import { ErrorPopup } from "@point_of_sale/app/errors/popups/error_popup";


patch(PaymentScreen.prototype, {
    async _isOrderValid() {
        var has_membership_products = false;
        this.currentOrder.get_orderlines().forEach(function (order_line) {
            if (order_line.product.membership) {
                has_membership_products = true;
            }
        });
        if (has_membership_products && !this.currentOrder.is_to_invoice()) {
            this.popup.add(ErrorPopup, {
                title: _t("Invoice Required"),
                body: _t(
                    "You should create an invoice if you sell membership products."
                ),
            });
            return false;
        }

        return await super._isOrderValid(...arguments);
    }
})