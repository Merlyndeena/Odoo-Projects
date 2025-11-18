from odoo import models, fields

class ResCompany(models.Model):
    _inherit = "res.company"

    division_applicable = fields.Boolean(string="Division Applicable")
