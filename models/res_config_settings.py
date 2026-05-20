# -*- coding: utf-8 -*-
from ast import literal_eval

from odoo import fields, models, api


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    auto_archive= fields.Boolean(string="enable auto archive",
                                       config_parameter='archive_stale_project.auto_archive')