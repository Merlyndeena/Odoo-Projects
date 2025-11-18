{
    'name': 'School Management',
    'version': '18.0.1.0',
    'summary': 'An ERP for school education',
    'description': """From student administration to exams, this covers all aspects of school administration""",
    'author': 'AGM',
    'maintainer': 'AGM',  # added maintainer
    'category': 'Education',
    'website': 'https://www.agmglobal.co/',
    'sequence': 1,
    'depends': ['base'],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
    'data':[
        'security/ir.model.access.csv',
        'views/view.xml',
    ]
}
