from odoo import models, fields

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    division_id = fields.Many2one('gaat.sales.division', string='Division')

