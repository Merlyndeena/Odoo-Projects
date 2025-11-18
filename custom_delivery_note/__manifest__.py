{
    'name': "Custom Delivery Note",
    'version': '18.0.0.2',
    'author': 'AGM Global Services',
    'description': """Custom Delivery Note""",
    'depends': ['sale_management', 'sale', 'stock', 'account', 'web', 'base'],
    'data': [
        'reports/report_template.xml',
        'reports/report_print.xml',
        'reports/delivery.xml',
        'views/emp_company_view.xml',
        'views/stock_picking_inherit_view.xml',

    ],

    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'AGPL-3',

}