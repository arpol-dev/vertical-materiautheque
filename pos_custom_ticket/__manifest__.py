{
    'name': "POS Custom Ticket",
    'version': '19.0.1.0.0',
    'license': 'LGPL-3',
    'depends': ['point_of_sale', 'sales_team'],
    'assets': {
        'point_of_sale._assets_pos': [
            'pos_custom_ticket/static/src/xml/pos_custom_ticket.xml',
        ],
    },
    'installable': True,
    'application': False,
}
