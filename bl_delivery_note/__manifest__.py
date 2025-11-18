{
    'name': "Custom Delivery Note",
    'version': '18.0.0.2',
    'author': 'AGM Global Services',
    'description': """Custom Delivery Note""",
    'depends': [ 'base','sale','stock','sale_stock','bl_custom',],
    'data': [
        'security/ir.model.access.csv',
        'reports/delivery.xml',
        'views/stock_picking_inherit_view.xml',


    ],

    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'AGPL-3',

}