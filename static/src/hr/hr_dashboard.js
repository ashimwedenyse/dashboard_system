/** @odoo-module **/

import { Dashboard } from "../dashboard/dashboard";
import { NumberCard } from "../dashboard/components/number_card";
import { PieChart } from "../dashboard/components/pie_chart";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class HRDashboard extends Dashboard {
    static template = "dashboard_system.HRDashboard";
    static components = { 
        ...Dashboard.components,
        NumberCard,
        PieChart 
    };

    setup() {
        super.setup();
        this.hrService = useService("hr.statistics");
    }

    async loadDashboardData() {
        this.state.isLoading = true;
        try {
            const data = await this.hrService.loadStatistics();
            this.state.statistics = data;
            this.state.items = this.getHRDashboardItems();
        } catch (error) {
            console.error('Error loading HR dashboard data:', error);
        } finally {
            this.state.isLoading = false;
        }
    }

    getHRDashboardItems() {
        const stats = this.state.statistics;
        return [
            {
                id: 'employee_count',
                component: 'NumberCard',
                props: {
                    title: 'Total Employees',
                    value: stats.employee_count || 0,
                    icon: 'fa-users',
                    color: 'primary'
                },
                size: 1
            },
            {
                id: 'present_today',
                component: 'NumberCard',
                props: {
                    title: 'Present Today',
                    value: stats.present_today || 0,
                    icon: 'fa-check-circle',
                    color: 'success'
                },
                size: 1
            },
            {
                id: 'on_leave',
                component: 'NumberCard',
                props: {
                    title: 'On Leave',
                    value: stats.on_leave || 0,
                    icon: 'fa-plane',
                    color: 'warning'
                },
                size: 1
            },
            {
                id: 'pending_requests',
                component: 'NumberCard',
                props: {
                    title: 'Pending Requests',
                    value: stats.pending_requests || 0,
                    icon: 'fa-clock',
                    color: 'info'
                },
                size: 1
            },
            {
                id: 'department_chart',
                component: 'PieChart',
                props: {
                    title: 'Employees by Department',
                    data: stats.department_data || { labels: [], values: [] }
                },
                size: 2
            }
        ];
    }

    openEmployees() {
        this.action.doAction("hr.open_view_employee_list_my");
    }

    openAttendance() {
        this.action.doAction("hr_attendance.hr_attendance_action");
    }

    openLeaves() {
        this.action.doAction("hr_holidays.open_ask_holidays");
    }

    openRecruitment() {
        this.action.doAction("hr_recruitment.hr_job_action");
    }
}

registry.category("lazy_components").add("HRDashboard", HRDashboard);