{
    'name': 'Sale Quotation Custom Fields',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Adds Subject and Description/Introduction fields to Quotations and print these fields in the Quotation pdf.',
    'description': """
    Adds Subject and Description/Introduction fields to Quotations and print these fields in the Quotation pdf
    """,
    'author': 'AGM',
    'depends': ['sale'],
    'data': [
        'report/sale_order_report.xml',
        'views/sale_order_view.xml',

    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
