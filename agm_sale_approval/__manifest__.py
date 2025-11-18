# -*- coding: utf-8 -*-
# This module and its content is copyright of AGM Cart Trading WLL
# - © AGM Cart Trading WLL 2025. All rights reserved.
{
    'name': "AGM Sale Approval",
    'version': '18.0.0.0',
    'author': 'AGM Global Services',
    'depends': ['base','sale_management','sale'],
    'summary': 'Assigns users for approving Sale orders exceeding the minimum amount',
    'description': """This module allows assigning users to approve Sale Orders when the amount exceeds a set limit""",
    'category': 'Sales',
    'website': 'https://www.agmglobal.co/',
    'license': 'OPL-1',
    'price': 20,
    'currency': 'USD',
    'data': [
        'security/ir.model.access.csv',
        'security/groups.xml',
        'views/approval.xml',
        'views/sale_order.xml',
    ],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': False,
    'auto_install': False,
}
