/** @odoo-module */

import { ProductsWidget } from "@point_of_sale/app/screens/product_screen/product_list/product_list";
import { patch } from "@web/core/utils/patch";
const {_t} = require("@web/core/l10n/translation");


patch(ProductsWidget.prototype, {
    async loadProductFromDB() {
        const {searchProductWord} = this.pos;
        if (!searchProductWord) {
            return;
        }
        const cleanedProductWord = searchProductWord.replace(/;product_tmpl_id:\d+$/, '');
        const domain = [
            "|",
            "|",
            ["name", "ilike", cleanedProductWord],
            ["default_code", "ilike", cleanedProductWord],
            ["barcode", "ilike", cleanedProductWord],
            ["available_in_pos", "=", true],
            ["sale_ok", "=", true],
        ];
        const {limit_categories, iface_available_categ_ids} = this.pos.config;
        if (limit_categories && iface_available_categ_ids.length > 0) {
            domain.push(["pos_categ_ids", "in", iface_available_categ_ids]);
        }
        try {
            const limit = 30;
            const ProductIds = await this.orm.call("product.product", "search", [
                [
                    "&",
                    [
                        "available_in_pos", "=", true
                    ],
                    [
                        "qty_available", ">", 0
                    ],
                    "|",
                    "|",
                    [
                        "name", "ilike", searchProductWord
                    ],
                    [
                        "default_code", "ilike", searchProductWord
                    ],
                    [
                        "barcode", "ilike", searchProductWord
                    ],
                ],
            ], {
                offset: this.state.currentOffset,
                limit: limit,
            });
            if (ProductIds.length) {
                await this.pos._addProducts(ProductIds, false);
            }
            this.updateProductList();
            return ProductIds;
        } catch (error) {
            if (error instanceof ConnectionLostError || error instanceof ConnectionAbortedError) {
                return this.popup.add(OfflineErrorPopup, {
                    title: _t("Network Error"),
                    body: _t("Product is not loaded. Tried loading the product from the server but there is a network error."),
                });
            } else {
                throw error;
            }
        }
    }
})