{
    'name': 'Digizilla',
    'version': '18.0',
    'category': 'Custom',
    'summary': 'Custom Digizilla Module',
    'description': 'Manage Digizilla records with custom views, reports, and security',
    'depends': ['base', 'mail', 'sale'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/digizilla_views.xml',
        'reports/report_digizilla_views.xml',

    ],

    'installable': True,
    'application': True,
}
