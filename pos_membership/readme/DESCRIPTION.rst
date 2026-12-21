This module extends the functionality of point of sale module, to
add informations related to the ``membership`` module (OCA/vertical-association).

For instance :

- It displays the membership state, the membership end date and the
  membership categories of the partners in the point of sale partner list.
  (Since 18.0 the partner is edited in the standard backend form, which
  already shows the membership information.)

**Partner List View**

.. figure:: ../static/description/pos_ui_partner_tree.png

- it raises an error, if cashier try to sell a membership product,
  without having selected the 'Invoice' option.

.. figure:: ../static/description/pos_warning_sell_membership_product.png
