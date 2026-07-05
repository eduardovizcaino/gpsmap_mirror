import json, datetime, pytz
from odoo import fields, models, http, _
from odoo.http import request

class controller_gpsmap_mirror(http.Controller):

    @http.route('/gpsmap/mirror/<string:md5_mirror>', type='http', auth='public', website=True)
    def portal_gpsmap_mirror(self, md5_mirror):
        time_now = datetime.datetime.utcnow()
        env = request.env(context=dict(request.env.context, show_address=True, no_tag_br=True))
        mirror = env['gps_mirror'].sudo()

        data = mirror.search([
            '&','&',
            ('start', '<=', time_now),
            ('end', '>=', time_now),
            ('key', '=', md5_mirror),            
        ])
        return request.render("gpsmap_mirror.frontend_mirror", {'vehicles': data.vehicle_ids, 'mirror_account': md5_mirror})
