# -*- coding: utf-8 -*-
# This module and its content is copyright of AGM Cart Trading WLL
# - © AGM Cart Trading WLL 2025. All rights reserved.

from odoo import models, fields, api

class SaleApprovalSteps(models.Model):
    _name = 'sale.approval.steps'
    _description = 'Approval Steps'

    type = fields.Selection([('sale', 'Sale')], string='Type', required=True)
    sequence = fields.Integer(string='Sequence', required=True)
    user_id = fields.Many2one('res.users', string='User',  required=True)
    minimum_amount = fields.Monetary(string='Minimum Amount', currency_field='currency_id', required=True)
    currency_id = fields.Many2one('res.currency', string='Currency', compute='_compute_currency', store=True, readonly=True)
    # is_final_approval = fields.Boolean(string='Final Approval')

    @api.depends('minimum_amount')
    def _compute_currency(self):
        for record in self:
            company = record.env.company
            record.currency_id = company.currency_id


