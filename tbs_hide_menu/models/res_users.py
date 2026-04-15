# -*- coding: utf-8 -*-

from odoo import models, fields, api, _, tools



class ResUsers(models.Model):
    _inherit = 'res.users'

    hidden_menu_ids = fields.Many2many('ir.ui.menu')
    hide_archive = fields.Boolean(string='Hide archive')
    hide_duplicate = fields.Boolean(string='Hide Duplicate')

    @api.model
    def get_hide_options(self, user_id=None):
        """Return UI action restrictions for the given user"""
        user = self.browse(user_id) if user_id else self.env.user

        # safety: ensure record exists
        if not user.exists():
            user = self.env.user

        return {
            'hide_duplicate': bool(user.hide_duplicate),
            'hide_archive': bool(user.hide_archive),
        }



    def write(self, vals):
        result = super(ResUsers, self).write(vals)
        if 'hidden_menu_ids' in vals:
            self.env.registry.clear_cache()
        return result







