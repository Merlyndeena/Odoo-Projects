from odoo import fields, models

class SchoolClassLine(models.Model):
    _name="school.class.line"
    _description = "School Class"

    cname = fields.Char(string="Class Name", required=True)
    tname = fields.Char(string="teacher Name", required=True)

    school_id = fields.Many2one("school.student", string="School")


