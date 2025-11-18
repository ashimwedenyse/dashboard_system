from odoo import models, fields, api

class DashboardConfig(models.Model):
    _name = 'dashboard.config'
    _description = 'Dashboard Configuration'

    name = fields.Char('Dashboard Name', required=True)
    user_id = fields.Many2one('res.users', 'User', required=True)
    dashboard_type = fields.Selection([
        ('sales', 'Sales'),
        ('crm', 'CRM'),
        ('hr', 'HR'),
        ('custom', 'Custom')
    ], 'Dashboard Type', required=True)
    
    widget_config = fields.Text('Widget Configuration', 
                               help='JSON configuration for dashboard widgets')
    is_active = fields.Boolean('Active', default=True)
    
    @api.model
    def get_user_dashboard_widgets(self, dashboard_type):
        """Get configured widgets for user dashboard"""
        config = self.search([
            ('user_id', '=', self.env.user.id),
            ('dashboard_type', '=', dashboard_type),
            ('is_active', '=', True)
        ], limit=1)
        
        if config and config.widget_config:
            import json
            return json.loads(config.widget_config)
        
        # Return default configuration
        return self._get_default_widgets(dashboard_type)
    
    def _get_default_widgets(self, dashboard_type):
        """Return default widget configuration for dashboard type"""
        defaults = {
            'sales': [
                {'id': 'sales_revenue', 'type': 'number', 'size': 1},
                {'id': 'monthly_sales', 'type': 'chart', 'size': 2},
                {'id': 'top_products', 'type': 'list', 'size': 1}
            ],
            'crm': [
                {'id': 'leads_count', 'type': 'number', 'size': 1},
                {'id': 'pipeline_chart', 'type': 'chart', 'size': 2},
                {'id': 'activities', 'type': 'list', 'size': 1}
            ],
            'hr': [
                {'id': 'employee_count', 'type': 'number', 'size': 1},
                {'id': 'attendance_chart', 'type': 'chart', 'size': 2},
                {'id': 'leave_requests', 'type': 'list', 'size': 1}
            ]
        }
        return defaults.get(dashboard_type, [])