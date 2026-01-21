from odoo import models, fields, api

class Task(models.Model):
    _inherit = "project.task"

    filter_user_id = fields.Many2one('res.users',string="Assigned To",index=True)

class FsmTaskUserFilter(models.Model):
    _name = 'fsm.task.user.filter'
    _description = 'FSM Sidebar User Filters'

    user_id = fields.Many2one('res.users', string='Me', required=True, default=lambda self: self.env.user, index=True, ondelete='cascade')
    filter_user_id = fields.Many2one('res.users', string='Assigned To', required=True)
    active = fields.Boolean(string='Active', default=True)
    assigned_checked = fields.Boolean(string='Checked', default=True)

    _sql_constraints = [
        ('user_filter_unique', 'unique(user_id, filter_user_id)', 'Filter already exists for this user!')
    ]

    @api.model
    def unlink_from_filter_user_id(self, user_id):
        return self.search([('user_filter_unique', '=', user_id)]).unlink()