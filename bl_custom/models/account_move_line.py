from odoo import models, fields, api

class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    image = fields.Binary("Image", copy=False)

    sale_description = fields.Text(related='sale_line_ids.name', string="Description", store=False)

class AccountMove(models.Model):
    _inherit = 'account.move'

    project_id = fields.Many2one(
        'project.project',
        string="Project",
        compute="_compute_project_id",
        store=True,
        readonly=False,
    )

    @api.depends('invoice_origin')
    def _compute_project_id(self):
        for move in self:
            sale_order = self.env['sale.order'].search([('name', '=', move.invoice_origin)], limit=1)
            move.project_id = sale_order.project_id if sale_order else False