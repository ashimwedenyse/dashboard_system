from odoo import models, fields, api


class ResUsers(models.Model):
    _inherit = 'res.users'

    dashboard_preference = fields.Selection([
        ('sales', 'Sales Dashboard'),
        ('crm', 'CRM Dashboard'),
        ('hr', 'HR Dashboard'),
        ('default', 'Default Dashboard')
    ], string='Default Dashboard', default='default')

    def _get_dashboard_action(self):
        """Determine which dashboard to redirect to based on user groups.

        Returns an external id string pointing to an ir.actions.client, e.g.:
            'dashboard_system.action_sales_dashboard'
        """
        self.ensure_one()

        # Prefer custom groups from this module if present
        if self.has_group('dashboard_system.group_sales_dashboard'):
            return 'dashboard_system.action_sales_dashboard'
        if self.has_group('dashboard_system.group_crm_dashboard'):
            return 'dashboard_system.action_crm_dashboard'
        if self.has_group('dashboard_system.group_hr_dashboard'):
            return 'dashboard_system.action_hr_dashboard'
        if self.has_group('dashboard_system.group_custom_dashboard'):
            return 'dashboard_system.action_default_dashboard'

        # Fallback to well-known built-in groups
        if self.has_group('sales_team.group_sale_manager') or self.has_group('sales_team.group_sale_salesman'):
            return 'dashboard_system.action_sales_dashboard'
        if self.has_group('crm.group_use_lead'):
            return 'dashboard_system.action_crm_dashboard'
        if self.has_group('hr.group_hr_manager') or self.has_group('hr.group_hr_user'):
            return 'dashboard_system.action_hr_dashboard'

        return 'dashboard_system.action_default_dashboard'

    @api.model
    def get_user_dashboard_config(self):
        """Return dashboard configuration for current user"""
        user = self.env.user
        return {
            'dashboard_action': user._get_dashboard_action(),
            'dashboard_preference': user.dashboard_preference,
            'user_groups': [group.xml_id or group.name for group in user.groups_id],
            'has_sales_access': user.has_group('dashboard_system.group_sales_dashboard') or user.has_group('sales_team.group_sale_salesman'),
            'has_crm_access': user.has_group('dashboard_system.group_crm_dashboard') or user.has_group('crm.group_use_lead'),
            'has_hr_access': user.has_group('dashboard_system.group_hr_dashboard') or user.has_group('hr.group_hr_user'),
        }
from odoo import models, fields, api


class ResUsers(models.Model):
    _inherit = 'res.users'

    dashboard_preference = fields.Selection([
        ('sales', 'Sales Dashboard'),
        ('crm', 'CRM Dashboard'),
        ('hr', 'HR Dashboard'),
        ('default', 'Default Dashboard')
    ], string='Default Dashboard', default='default')

    def _get_dashboard_action(self):
        """Determine which dashboard to redirect to based on user groups.

        Priority:
        1. Custom dashboard groups defined in this module
        2. Built-in sales/crm/hr groups
        3. Default dashboard
        """
        self.ensure_one()

        # Prefer custom groups from this module if present
        if self.has_group('dashboard_system.group_sales_dashboard'):
            return 'dashboard_system.action_sales_dashboard'
        if self.has_group('dashboard_system.group_crm_dashboard'):
            return 'dashboard_system.action_crm_dashboard'
        if self.has_group('dashboard_system.group_hr_dashboard'):
            return 'dashboard_system.action_hr_dashboard'
        if self.has_group('dashboard_system.group_custom_dashboard'):
            return 'dashboard_system.action_default_dashboard'

        # Fallback to well-known built-in groups
        if self.has_group('sales_team.group_sale_manager') or self.has_group('sales_team.group_sale_salesman'):
            return 'dashboard_system.action_sales_dashboard'
        if self.has_group('crm.group_use_lead'):
            return 'dashboard_system.action_crm_dashboard'
        if self.has_group('hr.group_hr_manager') or self.has_group('hr.group_hr_user'):
            return 'dashboard_system.action_hr_dashboard'

        return 'dashboard_system.action_default_dashboard'

    @api.model
    def get_user_dashboard_config(self):
        """Return dashboard configuration for current user"""
        user = self.env.user
        return {
            'dashboard_action': user._get_dashboard_action(),
            'dashboard_preference': user.dashboard_preference,
            'user_groups': [group.name for group in user.groups_id],
            'has_sales_access': user.has_group('dashboard_system.group_sales_dashboard') or user.has_group('sales_team.group_sale_salesman'),
            'has_crm_access': user.has_group('dashboard_system.group_crm_dashboard') or user.has_group('crm.group_use_lead'),
            'has_hr_access': user.has_group('dashboard_system.group_hr_dashboard') or user.has_group('hr.group_hr_user'),
        }
from odoo import models, fields, api
from odoo.http import request


class ResUsers(models.Model):
    _inherit = 'res.users'

    dashboard_preference = fields.Selection([
        ('sales', 'Sales Dashboard'),
        ('crm', 'CRM Dashboard'),
        ('hr', 'HR Dashboard'),
        ('default', 'Default Dashboard')
    ], string='Default Dashboard', default='default')

    def _get_dashboard_action(self):
        """Determine which dashboard to redirect to based on user groups"""
        self.ensure_one()

        # Check user groups and return appropriate dashboard action
        if self.has_group('sales_team.group_sale_manager'):
            return 'dashboard_system.action_sales_dashboard'
        elif self.has_group('sales_team.group_sale_salesman'):
            return 'dashboard_system.action_sales_dashboard'
        elif self.has_group('crm.group_use_lead'):
            return 'dashboard_system.action_crm_dashboard'
        elif self.has_group('hr.group_hr_manager'):
            return 'dashboard_system.action_hr_dashboard'
        elif self.has_group('hr.group_hr_user'):
            return 'dashboard_system.action_hr_dashboard'
        else:
            return 'dashboard_system.action_default_dashboard'

    @api.model
    def get_user_dashboard_config(self):
        """Return dashboard configuration for current user"""
        user = self.env.user
        return {
            'dashboard_action': user._get_dashboard_action(),
            'dashboard_preference': user.dashboard_preference,
            'user_groups': [group.name for group in user.groups_id],
            'has_sales_access': user.has_group('sales_team.group_sale_salesman'),
            'has_crm_access': user.has_group('crm.group_use_lead'),
            'has_hr_access': user.has_group('hr.group_hr_user'),
        }
from odoo import models, fields, api
from odoo.http import request

class ResUsers(models.Model):
    _inherit = 'res.users'

    dashboard_preference = fields.Selection([
        ('sales', 'Sales Dashboard'),
        ('crm', 'CRM Dashboard'),
        ('hr', 'HR Dashboard'),
        ('default', 'Default Dashboard')
    ], string='Default Dashboard', default='default')

    def _get_dashboard_action(self):
        """Determine which dashboard to redirect to based on user groups"""
        self.ensure_one()
        
        # Check user groups and return appropriate dashboard action
        if self.has_group('sales_team.group_sale_manager'):
            return 'dashboard_system.action_sales_dashboard'
        elif self.has_group('sales_team.group_sale_salesman'):
            return 'dashboard_system.action_sales_dashboard'
        elif self.has_group('crm.group_use_lead'):
            return 'dashboard_system.action_crm_dashboard'
        elif self.has_group('hr.group_hr_manager'):
            return 'dashboard_system.action_hr_dashboard'
        elif self.has_group('hr.group_hr_user'):
            return 'dashboard_system.action_hr_dashboard'
        else:
            return 'dashboard_system.action_default_dashboard'

    @api.model
    def get_user_dashboard_config(self):
        """Return dashboard configuration for current user"""
        user = self.env.user
        return {
            'dashboard_action': user._get_dashboard_action(),
            'dashboard_preference': user.dashboard_preference,
            'user_groups': [group.name for group in user.groups_id],
            'has_sales_access': user.has_group('sales_team.group_sale_salesman'),
            'has_crm_access': user.has_group('crm.group_use_lead'),
            'has_hr_access': user.has_group('hr.group_hr_user'),
        }