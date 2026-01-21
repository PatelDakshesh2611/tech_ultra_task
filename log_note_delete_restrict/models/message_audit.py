from odoo import models, fields, api

class MailMessageAudit(models.Model):
    _name = 'mail.message.audit'
    _description = 'Log for Deleted Messages'
    _order = 'create_date desc'

    user_id = fields.Many2one('res.users', string='Deleted By', default=lambda self: self.env.user)
    message_body = fields.Html(string='Original Content')
    reason = fields.Text(string='Reason for Deletion', required=True)
    res_model = fields.Char(string='Related Document Model')
    res_id = fields.Many2oneReference(string='Related Document ID', model_field='res_model')
    delete_date = fields.Datetime(string='Deletion Date', readonly=True,default=fields.Datetime.now)