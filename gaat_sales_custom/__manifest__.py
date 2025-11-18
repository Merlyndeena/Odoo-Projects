{
    'name': 'Gaat Sales Custom',
    'version': '18.0.0.2',
    'category': 'Sales',
    'summary': 'Custom Sales',
    'author': 'AGM Global',
    'depends': ['sale', 'purchase','stock','sale_management','account'],

    'data': [
        'views/division_views.xml',
        'views/send_po_wizard_view.xml',
        'views/send_po_wizard_action.xml',
        'views/sale_order_form.xml',
        'views/purchase_order_views.xml',
        'views/sale_order_view_inherit.xml',
        'views/purchase_order_view_inherit.xml',
        'views/res_company_views.xml',
        'views/stock_picking_views.xml',

        'security/ir.model.access.csv',
    ],

    'installable': True,
    'application': False,
}
