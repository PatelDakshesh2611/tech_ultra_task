from odoo import models, api, fields
from odoo.exceptions import UserError

class MailMessage(models.Model):
    _inherit = 'mail.message'

    @api.model
    def add_log_delete_audit(self, message_id, reason):
        message = self.browse(message_id)        
        if message.exists() and self.env.user.has_group('base.group_system'):            
            self.env['mail.message.audit'].create({
                'message_body': message.body,
                'reason': reason,
                'res_model': message.model,
                'res_id': message.res_id,                   
            })                        
        return True


    def unlink(self):
        """Delete the current record."""
        if not self.env.user.has_group('base.group_system'):
             raise UserError("Log notes are permanent records. Only administrators can delete them.")
        return super().unlink()

