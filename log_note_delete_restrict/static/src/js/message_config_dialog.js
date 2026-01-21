/** @odoo-module **/
import { MessageConfirmDialog } from "@mail/core/common/message_confirm_dialog";
import { patch } from "@web/core/utils/patch";
import { useState } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";
import { user } from "@web/core/user";
import { Component, onWillStart } from "@odoo/owl";



patch(MessageConfirmDialog.prototype, {
    setup() {
        super.setup();
        
        this.orm = useService("orm");
        this.notification = useService("notification");
        
        this.state = useState({
            reason: "",        
            isAdmin: true, 
        });
    
        onWillStart(async () => {
            this.state.isAdmin = await user.hasGroup("base.group_system");
        });        
      
    },

    async onClickConfirm() {
        if (!this.state.isAdmin) {
            this.props.close();
            return;
        }
        if (!this.state.reason.trim()) {
            this.notification.add("Reason is required.", { type: "danger" });
            return;
        }
        try{
            await this.orm.call("mail.message", "add_log_delete_audit", [], {
                    message_id: this.props.message.id,
                    reason: this.state.reason,
            });
        }
        catch(e){
            console.log('Your audit has not been stored in our database because of some issue')
        }
        super.onClickConfirm()
    }
});




import { registry } from "@web/core/registry";

const messageActionsRegistry = registry.category("mail.message/actions");
const deleteAction = messageActionsRegistry.get("delete");

if (deleteAction) {
    patch(deleteAction, {

        condition(component) {                                    
            const isEditable = component.props.message.editable;            
            const isAdmin = user.isAdmin;                            
            return isEditable && isAdmin;
        },
        
    });
}