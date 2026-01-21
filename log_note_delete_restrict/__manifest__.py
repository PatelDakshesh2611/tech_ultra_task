{
    'name': 'Mail - Log Note Delete Audit',
    'version': '18.0.0.1',
    'category': 'Productivity/Mail',
    'author':'Dakshesh Patel',
    'summary': 'Restrict log note deletion',
    'depends': ['mail'],
    'data': [
        'security/ir.model.access.csv',   
        'views/mail_message_views.xml'     
    ],
    'assets': {
        'web.assets_backend': [
            'log_note_delete_restrict/static/src/js/message_config_dialog.js',
            'log_note_delete_restrict/static/src/xml/message_config_dialog.xml',

        ],
    },
    'installable': True,
    'license': 'LGPL-3',
}