{
    'name': 'Dashboard System with Role-based Redirects',
    'version': '19.0.1.0.0',
    'category': 'Extra Tools',
    'summary': 'Role-based dashboards for Sales, CRM, and HR',
    'description': """
Role-based dashboard system with automatic login redirects.

Features:
- Sales Dashboard for sales teams
- CRM Dashboard for lead management
- HR Dashboard for human resources
- Automatic redirect based on user groups
- Real-time statistics and charts
- Responsive and mobile-friendly design
""",
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'depends': [
        'base',
        'web',
        'sale',
        'crm',
        'hr',
        'hr_attendance',
        'hr_holidays',
    ],
    'data': [
        'data/dashboard_data.xml',
        'data/user_groups.xml',
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/dashboard_actions.xml',
        'views/dashboard_menus.xml',
        'views/res_users_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'dashboard_system/static/src/services/*.js',
            'dashboard_system/static/src/dashboard/dashboard_action.js',
            'dashboard_system/static/src/dashboard/*.js',
            'dashboard_system/static/src/dashboard/*.xml',
            'dashboard_system/static/src/dashboard/*.scss',
            'dashboard_system/static/src/dashboard/components/*.js',
            'dashboard_system/static/src/dashboard/components/*.xml',
            'dashboard_system/static/src/sales/*.js',
            'dashboard_system/static/src/sales/*.xml',
            'dashboard_system/static/src/sales/*.scss',
            'dashboard_system/static/src/crm/*.js',
            'dashboard_system/static/src/crm/*.xml',
            'dashboard_system/static/src/crm/*.scss',
            'dashboard_system/static/src/hr/*.js',
            'dashboard_system/static/src/hr/*.xml',
            'dashboard_system/static/src/hr/*.scss',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}