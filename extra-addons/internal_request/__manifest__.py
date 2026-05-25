# Copyright 2025 - QUADIT (https://www.quadit.mx)
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

{
    'name': 'Solicitudes Internas',
    'version': '19.0.0.1',
    'author': 'QUADIT',
    'contributors': ['DavidRodríguez <david.arc.808@gmail.com',],
    'website': 'https://www.quadit.mx',
    'license': 'LGPL-3',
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

