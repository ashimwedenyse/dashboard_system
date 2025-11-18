/** @odoo-module **/

import { Component, onWillStart, useState, onMounted } from "@odoo/owl";
import { Layout } from "@web/search/layout";
import { useService } from "@web/core/utils/hooks";
import { rpc } from "@web/core/network/rpc";
import { DashboardItem } from "./components/dashboard_item";
import { registry } from "@web/core/registry";

export class Dashboard extends Component {
    static template = "dashboard_system.Dashboard";
    static components = { Layout, DashboardItem };

    setup() {
        this.action = useService("action");
        try {
            this.dashboardService = useService("dashboard.statistics");
        } catch (e) {
            // Fallback: if the service isn't registered, provide a minimal RPC-backed
            // implementation so the dashboard can still load data.
            this.dashboardService = {
                async loadStatistics() {
                    return await rpc('/dashboard/statistics');
                }
            };
        }
        this.state = useState({
            statistics: {},
            items: [],
            isLoading: true
        });

        onWillStart(async () => {
            await this.loadDashboardData();
        });
    }

    async loadDashboardData() {
        this.state.isLoading = true;
        try {
            const data = await this.dashboardService.loadStatistics();
            this.state.statistics = data;
            this.state.items = this.getDashboardItems();
        } catch (error) {
            console.error('Error loading dashboard data:', error);
        } finally {
            this.state.isLoading = false;
        }
    }

    getDashboardItems() {
        // Override in specific dashboard implementations
        return [];
    }

    openCustomers() {
        this.action.doAction("base.action_partner_form");
    }

    openSettings() {
        this.action.doAction("base_setup.action_general_configuration");
    }

    async refreshDashboard() {
        await this.loadDashboardData();
    }
}

registry.category("lazy_components").add("Dashboard", Dashboard);