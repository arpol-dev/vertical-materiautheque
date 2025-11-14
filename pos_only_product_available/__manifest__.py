{
    'name': 'Hide Products with Zero Qty in PoS',
    'version': '17.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Cache les produits avec quantité 0 du POS',
    'depends': ['point_of_sale'],  # dépendance à Odoo PoS
    "assets": {
        "point_of_sale._assets_pos": [
            "pos_only_product_available/static/src/js/product_screen.js",
        ],
    },
    'installable': True,
}