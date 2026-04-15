# -*- coding: utf-8 -*-
{
    'name': 'Hide Menus & Actions Per User',
    'summary': 'Hide menus, archive and duplicate actions per user',
    'description': """
        Hide Menus & Actions Per User
        =============================
        
        This module allows administrators to control user interface visibility by hiding menus and specific actions per user.
        
        Key Features:
        -------------
        - Hide specific menus per user
        - Hide "Archive" action
        - Hide "Duplicate" action
        - Improve security and usability
        - Easy configuration from user form
        
        Use Cases:
        ----------
        - Restrict access to sensitive menus and actions
        - Prevent users from duplicating records
        - Disable archiving for specific roles
        - Simplify user interface
        
        Notes:
        ------
        - Works across all models supporting archive and duplicate actions
        - No impact on core data integrity
    """,
    'author': 'Touch Business Solutions',
    'website': 'https://finaltouches.sa',
    'category': 'Tools',
    'version': '17.0.1.0.0',
    'license': 'LGPL-3',
    'depends': ['base', 'web'],
    'data': [
        'views/res_users_inherit.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'tbs_hide_menu_actions/static/src/js/*.js',
            'tbs_hide_menu_actions/static/src/xml/*.xml',
        ]
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'images': ['static/description/banner.png'],
}