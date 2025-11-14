{
    'name': "POS Custom Ticket",
    'version': '1.0',
    'depends': ['point_of_sale'],
    'assets': {
        'point_of_sale._assets_pos': [
            'pos_custom_ticket/static/src/js/pos_store_extend.js',
            'pos_custom_ticket/static/src/xml/pos_custom_ticket.xml',
        ],
    },
    'installable': True,
    'application': False,
}