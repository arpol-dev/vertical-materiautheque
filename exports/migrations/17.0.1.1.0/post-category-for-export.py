from openupgradelib import openupgrade


def get_parent(categ):
    while categ.parent_id:
        categ = categ.parent_id

    return categ


@openupgrade.migrate()
def migrate(env, version):
    for product in env['product.template'].search([], limit=None):
        categs = env['product.public.category']
        if len(product.public_categ_ids) == 1:
            categs += get_parent(product.public_categ_ids[0])
        else:
            for categ in product.public_categ_ids:
                categ = get_parent(categ)
                if categ.id not in (107, 106, 84, 83):
                    categs += categ

        if len(categs) == 1:
            product.category_for_export = categs.id
