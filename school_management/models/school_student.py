from odoo import fields, models



#model for school
class SchoolStudent(models.Model):
    _name="school.student"
    _description = "School Student"

    name = fields.Char(string="School Name", required=True)
    principal_name = fields.Char(string="Principal Name")
    email = fields.Char(string="Email")
    phone = fields.Char(string="Phone Number")
    address = fields.Text(string="Address")
    teacher_ids = fields.One2many("school.teacher", "school_id", string="Teachers")


class SchoolTeacher(models.Model):
    _name = "school.teacher"
    _description = "School Teacher"

    name = fields.Char(string="Teacher Name", required=True)
    subject = fields.Char(string="Subject")
    phone = fields.Char(string="Phone Number")
    email = fields.Char(string="Email")
    school_id = fields.Many2one("school.student", string="School", required=True)




