/** @odoo-module **/

import { Component } from "@odoo/owl";

export class NumberCard extends Component {
    static template = "dashboard_system.NumberCard";
    static props = {
        title: String,
        value: [String, Number],
        subtitle: { type: String, optional: true },
        icon: { type: String, optional: true },
        color: { type: String, optional: true }
    };

    get formattedValue() {
        const value = this.props.value;
        if (typeof value === 'number') {
            return value.toLocaleString();
        }
        return value;
    }
}