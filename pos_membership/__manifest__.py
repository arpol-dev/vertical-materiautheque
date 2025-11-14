# Copyright (C) 2022-Today GRAP (http://www.grap.coop)
# @author Sylvain LE GAL (https://twitter.com/legalsylvain)
# License AGPL-3 - See http://www.gnu.org/licenses/agpl-3.0.html

{
    "name": "Point of Sale - Membership",
    "summary": "Implement features of membership module in the Point of sale UI.",
    "version": "17.0.1.0.0",
    "category": "Point of Sale",
    "maintainers": ["legalsylvain"],
    "author": "GRAP,Odoo Community Association (OCA)",
    "website": "https://github.com/OCA/pos",
    "license": "AGPL-3",
    "depends": ["point_of_sale", "membership", "membership_extension"],
    "assets": {
        "point_of_sale._assets_pos": [
            "pos_membership/static/src/css/pos_membership.css",
            "pos_membership/static/src/xml/PartnerDetailsEdit.xml",
            "pos_membership/static/src/xml/PartnerLine.xml",
            "pos_membership/static/src/xml/PartnerList.xml",
            "pos_membership/static/src/js/PosStore.js",
            "pos_membership/static/src/js/PaymentScreen.js",
            "pos_membership/static/src/js/PartnerLine.js",
        ],
    },
    "demo": [
        "demo/res_partner.xml",
    ],
    "installable": True,
}
