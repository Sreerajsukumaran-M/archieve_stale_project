# -*- coding: utf-8 -*-
{
    'name': 'archieve stale project',
    'version': '1.0',
    'summary': 'archieve stale project',
    'category': 'Real Estate',
    'depends': ['base','project'],
    'data': [
        'security/ir.model.access.csv',
        'views/res_config_settings_view.xml',
        'views/project_project_view.xml',
        'data/task_archieve_action_view.xml',
    ],
    'installable': True,
    'application': True,
}