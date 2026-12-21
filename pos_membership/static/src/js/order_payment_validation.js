import { _t } from "@web/core/l10n/translation";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { patch } from "@web/core/utils/patch";
import OrderPaymentValidation from "@point_of_sale/app/utils/order_payment_validation";

patch(OrderPaymentValidation.prototype, {
    hasMembershipProducts() {
        return this.order
            .getOrderlines()
            .some((line) => line.product_id?.product_tmpl_id?.membership);
    },

    async isOrderValid(isForceValidate) {
        if (this.hasMembershipProducts() && !this.order.isToInvoice()) {
            this.pos.dialog.add(AlertDialog, {
                title: _t("Invoice Required"),
                body: _t("You should create an invoice if you sell membership products."),
            });
            return false;
        }
        return await super.isOrderValid(...arguments);
    },
});
