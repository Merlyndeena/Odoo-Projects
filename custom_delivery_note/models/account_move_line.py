from odoo import models, fields

class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    image = fields.Binary("Image", copy=False)

    sale_description = fields.Text(related='sale_line_ids.name', string="Description", store=False)
