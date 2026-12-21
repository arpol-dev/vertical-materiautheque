import { patch } from "@web/core/utils/patch";
import { ProductScreen } from "@point_of_sale/app/screens/product_screen/product_screen";

patch(ProductScreen.prototype, {
    // Recherche serveur (touche Entrée) : même filtre que le chargement initial
    loadProductFromDBDomain(searchProductWord) {
        return [
            ...super.loadProductFromDBDomain(searchProductWord),
            "|",
            ["is_storable", "=", false],
            ["qty_available", ">", 0],
        ];
    },
});
