/** @odoo-module **/

import { Dashboard } from "../dashboard/dashboard";
import { NumberCard } from "../dashboard/components/number_card";
import { PieChart } from "../dashboard/components/pie_chart";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class SalesDashboard extends Dashboard {
    static template = "dashboard_system.SalesDashboard";
    static components = { 
        ...Dashboard.components,
        NumberCard,
        PieChart 
    };

    setup() {
        super.setup();
        this.salesService = useService("sales.statistics");
    }

    async loadDashboardData() {
        this.state.isLoading = true;
        try {
            const data = await this.salesService.loadStatistics();
            this.state.statistics = data;
            this.state.items = this.getSalesDashboardItems();
        } catch (error) {
            console.error('Error loading sales dashboard data:', error);
        } finally {
            this.state.isLoading = false;
        }
    }

    getSalesDashboardItems() {
        const stats = this.state.statistics;
        return [
            {
                id: 'total_revenue',
                component: 'NumberCard',
                props: {
                    title: 'Total Revenue',
                    value: stats.total_revenue || 0,
                    icon: 'fa-money',
                    color: 'success'
                },
                size: 1
            },
            {
                id: 'monthly_sales',
                component: 'NumberCard',
                props: {
                    title: 'Monthly Sales',
                    value: stats.monthly_sales || 0,
                    icon: 'fa-chart-line',
                    color: 'primary'
                },
                size: 1
            },
            {
                id: 'pending_orders',
                component: 'NumberCard',
                props: {
                    title: 'Pending Orders',
                    value: stats.pending_orders || 0,
                    icon: 'fa-clock',
                    color: 'warning'
                },
                size: 1
            },
            {
                id: 'top_products_chart',
                component: 'PieChart',
                props: {
                    title: 'Top Products',
                    data: stats.top_products_data || { labels: [], values: [] }
                },
                size: 2
            }
        ];
    }

    openSalesOrders() {
        this.action.doAction("sale.action_orders");
    }

    openQuotations() {
        this.action.doAction("sale.action_quotations_with_onboarding");
    }

    openProducts() {
        this.action.doAction("product.product_template_action_all");
    }

    openCustomers() {
        this.action.doAction({
            type: 'ir.actions.act_window',
            name: 'Customers',
            res_model: 'res.partner',
            views: [[false, 'kanban'], [false, 'list'], [false, 'form']],
            domain: [['is_company', '=', true], ['customer_rank', '>', 0]],
            context: {'default_is_company': true, 'default_customer_rank': 1}
        });
    }
}

registry.category("lazy_components").add("SalesDashboard", SalesDashboard);