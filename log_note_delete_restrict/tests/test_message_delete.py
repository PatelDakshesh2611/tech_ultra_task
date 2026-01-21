# -*- coding: utf-8 -*-
from odoo.tests import common, tagged
from odoo.exceptions import UserError


@tagged('post_install', '-at_install')
class TestMessageDeleteAudit(common.TransactionCase):

    def setUp(self):
        super(TestMessageDeleteAudit, self).setUp()
        self.test_partner = self.env['res.partner'].create({'name': 'Audit Test Partner'})
        self.message = self.env['mail.message'].create({
            'body': 'Content to be audited',
            'model': 'res.partner',
            'res_id': self.test_partner.id,
            'message_type': 'comment',
        })
        self.standard_user = self.env['res.users'].create({
            'name': 'Standard User',
            'login': 'std_user_audit',
            'email': 'std@audit.com',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id])]
        })

    def test_01_standard_user_unlink_denied(self):
        """ Test that a regular user is blocked by the unlink override """
        with self.assertRaises(UserError, msg="Log notes are permanent records. Only administrators can delete them."):
            self.message.with_user(self.standard_user).unlink()

    def test_02_admin_audit_creation(self):
        """ Test that add_log_delete_audit correctly creates the record """
        reason = "Accidental duplicate entry"

        result = self.env['mail.message'].add_log_delete_audit(self.message.id, reason)
        self.assertTrue(result)

        audit_log = self.env['mail.message.audit'].search([
            ('res_id', '=', self.test_partner.id),
            ('reason', '=', reason)
        ])
        self.assertEqual(len(audit_log), 1, "Audit log should have been created")
        self.assertIn('Content to be audited', audit_log.message_body)

    def test_03_admin_unlink_allowed(self):
        """ Test that an admin can still perform the actual deletion """
        self.message.unlink()
        self.assertFalse(self.message.exists(), "Admin should be able to delete the message")