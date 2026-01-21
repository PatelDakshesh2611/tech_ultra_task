{
    'name': 'FSM Calendar Sidebar Filter',
    'version': '18.0.0.1',
    'category': 'Industry/Field Service',
    'author': 'Dakshesh Patel',
    'summary': 'Adds a user filter to the FSM Calendar view',
    'depends': ['industry_fsm','project'],
    'data': [
        'security/ir.model.access.csv',
        'views/project_task_views.xml',
    ],
    'installable': True,
    'application': False,
}