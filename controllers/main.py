from odoo import http
from odoo.http import request
from odoo.addons.web.controllers.home import Home
import json


class DashboardHome(Home):
    @http.route('/', type='http', auth="none")
    def index(self):
        """Override home page to ensure proper redirect to /web"""
        return request.redirect('/web')

    @http.route('/odoo', type='http', auth="none")
    def odoo_index(self):
        """Override /odoo route to redirect to /web"""
        return request.redirect('/web')

    @http.route(['/web', '/odoo', '/odoo/<path:subpath>', '/scoped_app/<path:subpath>'], type='http', auth="none")
    def web_client(self, s_action=None, subpath=None, **kw):
        """Override web_client to handle /odoo/action-* redirects"""
        # Check if this is an /odoo/action-* request
        if subpath and subpath.startswith('action-'):
            # For action requests, redirect to login without redirect parameter
            if not request.session.uid:
                return request.redirect('/web/login')
            # If authenticated, let parent handle it
            return super().web_client(s_action=s_action, subpath=subpath, **kw)

        # For all other requests, call parent method
        return super().web_client(s_action=s_action, subpath=subpath, **kw)

    @http.route('/web/login', type='http', auth="none", methods=['GET', 'POST'], csrf=False)
    def web_login(self, redirect=None, **kw):
        """Override login to redirect to appropriate dashboard"""
        response = super().web_login(redirect=redirect, **kw)

        if request.httprequest.method == 'POST' and request.uid:
            # User successfully logged in
            user = request.env.user
            dashboard_action = user._get_dashboard_action()

            # Only redirect if user has a specific dashboard group (not just the default)
            has_dashboard_group = (
                user.has_group('dashboard_system.group_sales_dashboard') or
                user.has_group('dashboard_system.group_crm_dashboard') or
                user.has_group('dashboard_system.group_hr_dashboard') or
                user.has_group('dashboard_system.group_custom_dashboard')
            )

            if dashboard_action and not redirect and has_dashboard_group:
                # Redirect to user's dashboard
                redirect_url = f'/web#action={dashboard_action}'
                return request.redirect(redirect_url)

        return response

    @http.route('/hybridaction/<action>', type='http', auth='none', methods=['GET', 'POST'])
    def handle_hybrid_action(self, action, **kw):
        """Handle browser extension requests to prevent 404 errors"""
        # Return empty JSON response for extension requests
        return http.Response('{}', status=200, content_type='application/json')


class DashboardController(http.Controller):
    @http.route('/dashboard/statistics', type='jsonrpc', auth='user')
    def get_dashboard_statistics(self):
        """Return general dashboard statistics"""
        return {
            'orders_count': self._get_orders_count(),
            'revenue': self._get_revenue(),
            'active_users': self._get_active_users(),
            'system_health': self._get_system_health(),
        }

    @http.route('/hybridaction/zybTrackerStatisticsAction', type='http', auth='none', methods=['GET', 'POST'])
    def handle_tracker_action(self, **kw):
        """Handle browser extension tracker requests to prevent 404 errors"""
        # Return empty JSON response for extension requests
        return http.Response('{}', status=200, content_type='application/json')

    @http.route('/hybridaction/<action>', type='http', auth='none', methods=['GET', 'POST'])
    def handle_hybrid_action(self, action, **kw):
        """Handle other browser extension requests to prevent 404 errors"""
        # Return empty response for extension requests
        return http.Response('', status=200, content_type='application/json')

    @http.route('/dashboard/sales/statistics', type='jsonrpc', auth='user')
    def get_sales_statistics(self):
        """Return sales-specific statistics"""
        SaleOrder = request.env['sale.order']
        domain = [('state', 'in', ['sale', 'done'])]

        return {
            'total_sales': SaleOrder.search_count(domain),
            'monthly_revenue': self._get_monthly_sales_revenue(),
            'top_products': self._get_top_selling_products(),
            'sales_pipeline': self._get_sales_pipeline(),
            'team_performance': self._get_sales_team_performance(),
        }

    @http.route('/dashboard/crm/statistics', type='jsonrpc', auth='user')
    def get_crm_statistics(self):
        """Return CRM-specific statistics"""
        Lead = request.env['crm.lead']

        return {
            'leads_count': Lead.search_count([]),
            'opportunities_count': Lead.search_count([('type', '=', 'opportunity')]),
            'conversion_rate': self._get_conversion_rate(),
            'pipeline_value': self._get_pipeline_value(),
            'activity_summary': self._get_activity_summary(),
        }

    @http.route('/dashboard/hr/statistics', type='jsonrpc', auth='user')
    def get_hr_statistics(self):
        """Return HR-specific statistics"""
        Employee = request.env['hr.employee']

        return {
            'employee_count': Employee.search_count([]),
            'attendance_summary': self._get_attendance_summary(),
            'leave_requests': self._get_leave_requests(),
            'recruitment_stats': self._get_recruitment_stats(),
            'performance_metrics': self._get_performance_metrics(),
        }

    def _get_orders_count(self):
        """Get total orders count"""
        return request.env['sale.order'].search_count([])

    def _get_revenue(self):
        """Get total revenue"""
        orders = request.env['sale.order'].search([
            ('state', 'in', ['sale', 'done'])
        ])
        return sum(orders.mapped('amount_total'))

    def _get_active_users(self):
        """Get active users count"""
        return request.env['res.users'].search_count([('active', '=', True)])

    def _get_system_health(self):
        """Get system health metrics"""
        return {
            'database_size': 'N/A',  # Would need DB query
            'uptime': 'N/A',  # Would need system info
            'error_rate': 0.0,
        }

    def _get_monthly_sales_revenue(self):
        """Get monthly sales revenue data"""
        # Implementation for monthly revenue calculation
        return []

    def _get_top_selling_products(self):
        """Get top selling products"""
        # Implementation for top products
        return []

    def _get_sales_pipeline(self):
        """Get sales pipeline data"""
        return []

    def _get_sales_team_performance(self):
        """Get sales team performance"""
        return []

    def _get_conversion_rate(self):
        """Get lead conversion rate"""
        return 0.0

    def _get_pipeline_value(self):
        """Get pipeline value"""
        return 0.0

    def _get_activity_summary(self):
        """Get activity summary"""
        return []

    def _get_attendance_summary(self):
        """Get attendance summary"""
        return []

    def _get_leave_requests(self):
        """Get leave requests"""
        return []

    def _get_recruitment_stats(self):
        """Get recruitment statistics"""
        return []

    def _get_performance_metrics(self):
        """Get performance metrics"""
        return []