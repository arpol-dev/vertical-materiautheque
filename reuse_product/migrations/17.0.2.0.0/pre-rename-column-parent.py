def migrate(cr, version):
    cr.execute("alter table family rename column parent to parent_id;")
