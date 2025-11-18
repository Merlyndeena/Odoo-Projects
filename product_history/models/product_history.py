# -*- coding: utf-8 -*-
# This module and its content is copyright of AGM Cart Trading WLL
# - © AGM Cart Trading WLL 2025. All rights reserved.
from odoo import models, fields, api

class ProductHistoryLine(models.Model):
    _name = 'product.history.line'
    _description = 'Product History Line'

    date_time = fields.Datetime(string='Date and Time', default=fields.Datetime.now)
    name_of_field = fields.Char(string='Field Name')
    old_value = fields.Char(string='Old Value')
    new_value = fields.Char(string='New Value')
    done_by = fields.Many2one('res.users', string='Done By', default=lambda self: self.env.uid)
    product_tmpl_id = fields.Many2one('product.template', string='Product Template')


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    history_line_ids = fields.One2many('product.history.line', 'product_tmpl_id')

    @api.model
    def create(self, vals):
        record = super().create(vals)
        self.env['product.history.line'].create({
            'product_tmpl_id': record.id,
            'date_time': fields.Datetime.now(),
            'name_of_field': 'New Record',
            'old_value': 'N/A',
            'new_value': str(vals),
            'done_by': self.env.uid
        })
        return record

    def write(self, vals):
        for record in self:
            old_values = {field: str(getattr(record, field)) for field in vals if field in record._fields}
            res = super().write(vals)
            for field, new_value in vals.items():
                old_value = old_values.get(field)
                if old_value and old_value != str(new_value):
                    self.env['product.history.line'].create({
                        'product_tmpl_id': record.id,
                        'date_time': fields.Datetime.now(),
                        'name_of_field': field,
                        'old_value': old_value,
                        'new_value': str(new_value),
                        'done_by': self.env.uid
                    })
        return res


class ProductAttributeLine(models.Model):
    _inherit = 'product.template.attribute.line'

    @api.model
    def create(self, vals):
        record = super().create(vals)
        attribute_name = record.attribute_id.name if record.attribute_id else 'None'
        value_names = record.value_ids.mapped('name') if record.value_ids else []
        self.env['product.history.line'].create({
            'product_tmpl_id': record.product_tmpl_id.id,
            'date_time': fields.Datetime.now(),
            'name_of_field': f'New Attribute Line: {attribute_name}',
            'old_value': 'N/A',
            'new_value': ', '.join(value_names),
            'done_by': self.env.uid
        })
        return record

    def write(self, vals):
        res = super().write(vals)
        for record in self:
            old_values = record.value_ids.mapped('name') if record.value_ids else []
            if 'value_ids' in vals:
                new_values = []
                for command in vals['value_ids']:
                    if command[0] == 6:
                        new_values = self.env['product.attribute.value'].browse(command[2]).mapped('name')
                    elif command[0] == 0:
                        new_values.append(command[2].get('name'))
                    elif command[0] in [2, 3]:
                        new_values.append('Deleted')
                if set(old_values) != set(new_values):
                    attribute_name = record.attribute_id.name if record.attribute_id else 'None'
                    self.env['product.history.line'].create({
                        'product_tmpl_id': record.product_tmpl_id.id,
                        'date_time': fields.Datetime.now(),
                        'name_of_field': f'Attribute: {attribute_name}',
                        'old_value': ', '.join(old_values),
                        'new_value': ', '.join(new_values),
                        'done_by': self.env.uid
                    })
        return res
