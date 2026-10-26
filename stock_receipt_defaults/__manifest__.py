{
    "name": "Stock receipt defaults",
    "version": "19.0.1.0.0",
    "summary": "module donnant des valeurs par defaut aux attributs d'un produit quand créé depuis une réception",
    "category": "Inventory",
    "license": "AGPL-3",
    "depends": [
        "stock",
        "mnk_stock_picking_origin",
        "reuse_product",
    ],
    'data': [
        'views/stock_picking_views.xml',
    ],
    "installable": True,
}
