{
    'name': 'Hide Products with Zero Qty in PoS',
    'version': '19.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Hide storable products without stock in the PoS',
    'license': 'LGPL-3',
    'depends': ['point_of_sale'],
    "assets": {
        "point_of_sale._assets_pos": [
            "pos_only_product_available/static/src/js/product_screen.js",
        ],
    },
    'installable': True,
}
