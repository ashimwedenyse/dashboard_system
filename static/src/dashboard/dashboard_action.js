/** @odoo-module **/

import { Component } from "@odoo/owl";
import { LazyComponent } from "@web/core/assets";
import { registry } from "@web/core/registry";

export class DashboardActionLoader extends Component {
    static components = { LazyComponent };
    static template = "dashboard_system.DashboardActionLoader";
}

registry.category("actions").add("dashboard_system.dashboard_action", DashboardActionLoader);
registry.category("actions").add("dashboard_system.sales_dashboard_action", DashboardActionLoader);
registry.category("actions").add("dashboard_system.crm_dashboard_action", DashboardActionLoader);
registry.category("actions").add("dashboard_system.hr_dashboard_action", DashboardActionLoader);