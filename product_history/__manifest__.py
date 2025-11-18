# -*- coding: utf-8 -*-
# This module and its content is copyright of AGM Company
# - © AGM Company 2025. All rights reserved.

{
    'name': 'Product History',
    'version': '18.0.0.2',
    'author': 'AGM Global Services',
    'depends': ['base', 'product'],
    'summary': 'Tracks and displays changes made to product data.',
    'description': """
        Product History helps in tracking and displaying any changes made 
        to the details of a product. The modifications are visible once the record 
        is saved, providing better data transparency and traceability.
    """,
    'category': 'Sales',
    'website': 'https://www.agmglobal.co/',
    'license': 'OPL-1',
    'price': 20,
    'currency': 'USD',

    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
    ],

    'images': ['static/description/banner.png'],
    'application': False,
    'installable': True,
    'auto_install': False,
}
