/** @odoo-module **/

import { Dashboard } from "../dashboard/dashboard";
import { NumberCard } from "../dashboard/components/number_card";
import { PieChart } from "../dashboard/components/pie_chart";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class CRMDashboard extends Dashboard {
    static template = "dashboard_system.CRMDashboard";
    static components = { 
        ...Dashboard.components,
        NumberCard,
        PieChart 
    };

    setup() {
        super.setup();
        this.crmService = useService("crm.statistics");
    }

    async loadDashboardData() {
        this.state.isLoading = true;
        try {
            const data = await this.crmService.loadStatistics();
            this.state.statistics = data;
            this.state.items = this.getCRMDashboardItems();
        } catch (error) {
            console.error('Error loading CRM dashboard data:', error);
        } finally {
            this.state.isLoading = false;
        }
    }

    getCRMDashboardItems() {
        const stats = this.state.statistics;
        return [
            {
                id: 'leads_count',
                component: 'NumberCard',
                props: {
                    title: 'Total Leads',
                    value: stats.leads_count || 0,
                    icon: 'fa-users',
                    color: 'info'
                },
                size: 1
            },
            {
                id: 'opportunities_count',
                component: 'NumberCard',
                props: {
                    title: 'Opportunities',
                    value: stats.opportunities_count || 0,
                    icon: 'fa-star',
                    color: 'success'
                },
                size: 1
            },
            {
                id: 'pipeline_value',
                component: 'NumberCard',
                props: {
                    title: 'Pipeline Value',
                    value: stats.pipeline_value || 0,
                    icon: 'fa-money-bill',
                    color: 'primary'
                },
                size: 1
            },
            {
                id: 'conversion_rate',
                component: 'NumberCard',
                props: {
                    title: 'Conversion Rate',
                    value: `${stats.conversion_rate || 0}%`,
                    icon: 'fa-percentage',
                    color: 'warning'
                },
                size: 1
            },
            {
                id: 'pipeline_stages_chart',
                component: 'PieChart',
                props: {
                    title: 'Pipeline by Stage',
                    data: stats.pipeline_stages_data || { labels: [], values: [] }
                },
                size: 2
            }
        ];
    }

    openLeads() {
        this.action.doAction("crm.crm_lead_all_leads");
    }

    openOpportunities() {
        this.action.doAction("crm.crm_lead_opportunities");
    }

    openActivities() {
        this.action.doAction("mail.mail_activity_action");
    }

    createLead() {
        this.action.doAction({
            type: 'ir.actions.act_window',
            name: 'New Lead',
            res_model: 'crm.lead',
            views: [[false, 'form']],
            target: 'new',
            context: {'default_type': 'lead'}
        });
    }
}

registry.category("lazy_components").add("CRMDashboard", CRMDashboard);