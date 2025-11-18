{
    'name': 'Bl Custom Quotation report',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Customizes Quotation Report',
    'author':'AGM Global Services',
    'website':'https://www.agmservices.co/',
    'depends': ['base', 'sale', 'sale_management', 'stock','account','purchase','product'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_order_line.xml',
        'views/sale_order.xml',
        'views/custom_header.xml',
        'views/account_view_move_form.xml',
        'reports/quotation_report.xml',
        'reports/report_template_header.xml',
        'reports/report_print.xml',
        'reports/invoice_report.xml',
    ],

    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}


