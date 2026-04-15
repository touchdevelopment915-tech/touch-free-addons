# -*- coding: utf-8 -*-

from odoo import models, fields, api, _, tools
from odoo.http import request



class Menu(models.Model):
    _inherit = 'ir.ui.menu'

    @api.returns('self')
    def _filter_visible_menus(self):
        visible_ids = self._visible_menu_ids(request.session.debug if request else False)
        hidden_menus = self.env.user.hidden_menu_ids.ids
        if not self.env.user.has_group('base.group_system'):
            for menu in hidden_menus:
                visible_ids.discard(menu)
        return self.filtered(lambda menu: menu.id in visible_ids)

