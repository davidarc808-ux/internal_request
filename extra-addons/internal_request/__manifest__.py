{
    'name': 'Solicitudes Internas',
    'version': '1.0',
    'category': 'Human Resources',
    'depends': ['base', 'hr', 'mail'], 
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'security/rules.xml',
        'data/sequence.xml',
        'views/internal_request_views.xml',
        'views/menus.xml',
    ],
    'installable': True,
    'application': True,
}