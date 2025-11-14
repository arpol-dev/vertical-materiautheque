/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/store/pos_store";

const originalGetReceiptHeaderData = PosStore.prototype.getReceiptHeaderData;

patch(PosStore.prototype, {
    getReceiptHeaderData(order) {
        const data = originalGetReceiptHeaderData.call(this, order);
        if (order.client) {
            data.client = order.client;
        } else if (order.partner) {
            data.client = order.partner;
        }
        data.cashier_email = order.cashier.email
        return data;
    },
}, );
