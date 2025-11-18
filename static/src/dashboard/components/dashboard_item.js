/** @odoo-module **/

import { Component } from "@odoo/owl";

export class DashboardItem extends Component {
    static template = "dashboard_system.DashboardItem";
    static props = {
        size: { type: Number, optional: true },
        slots: { type: Object, optional: true }
    };

    get containerStyle() {
        const size = this.props.size || 1;
        return `width: ${18 * size}rem; min-height: 200px;`;
    }
}