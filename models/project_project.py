# -*- coding: utf-8 -*-
from ast import literal_eval
from datetime import timedelta

from odoo import fields, models, api
from odoo.tools.safe_eval import safe_eval


class ProjectProject(models.Model):
    _inherit = 'project.project'

    task_project_id = fields.Many2one('project.task.type',string='Project stages')
    domain = fields.Char(
        compute="_compute_stages"
    )

    def _compute_stages(self):
        for record in self:
            self.domain = [('id', '=', record.task_ids.stage_id.ids)]

    def archieve_task(self):
        date=fields.Date.today() - timedelta(days=30)
        auto_archive_1 = self.env['ir.config_parameter'].sudo().get_param('archive_stale_project.auto_archive')

        project=self.env['project.project'].search([])
        for record in project:
            tasks=self.env['project.task'].search([('project_id', '=', record),('stage_id','=',record.task_project_id.id)])
            for task in tasks:
                is_active=0
                if task.timesheet_ids and auto_archive_1:
                    for i in task.timesheet_ids:
                        if i.date <= date:
                            is_active = 1
                        else:
                            is_active = 0
                            break

                if is_active ==1:
                    task.message_post(
                        body=f"Task is archieved ,beacuse their is no timesheet in 30 days",
                    )
                    task.active = False



