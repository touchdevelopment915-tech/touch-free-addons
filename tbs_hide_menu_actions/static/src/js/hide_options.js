/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { session } from "@web/session";
import { ActionMenus } from "@web/search/action_menus/action_menus";
import { useState } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";


patch(ActionMenus.prototype, {
    setup() {
        super.setup(...arguments);
        this.orm = useService("orm");
        this.hideOptions = useState({
            hide_duplicate: false,
            hide_archive: false,
        });
        this.loadOptionItems();

    },

    async loadOptionItems() {
        const userId = session.user_id;
        const hideObjects = await this.orm.call('res.users', 'get_hide_options', [userId]);
        Object.assign(this.hideOptions, hideObjects);

    }

});
