from odoo import models, fields, api, _

class InternalRequest(models.Model):
    _name = 'internal.request'
    _description = 'Solicitud Interna'
    _inherit = ['mail.thread', 'mail.activity.mixin'] # Extra: Chatter

    name = fields.Char(string='Referencia', required=True, copy=False, readonly=True, default=lambda self: _('Nuevo'))
    employee_id = fields.Many2one('hr.employee', string='Empleado', default=lambda self: self.env.user.employee_id)
    department_id = fields.Many2one('hr.department', string='Departamento', related='employee_id.department_id', store=True)
    request_type = fields.Selection([
        ('it', 'IT'),
        ('purchase', 'Compras'),
        ('maint', 'Mantenimiento')
    ], string='Tipo de Solicitud', required=True)
    description = fields.Text(string='Descripción')
    priority = fields.Selection([
        ('0', 'Baja'),
        ('1', 'Media'),
        ('2', 'Alta')
    ], string='Prioridad', default='1')
    state = fields.Selection([
        ('draft', 'Borrador'),
        ('process', 'En Proceso'),
        ('approved', 'Aprobado'),
        ('rejected', 'Rechazado')
    ], string='Estado', default='draft', tracking=True)
    assigned_to = fields.Many2one('res.users', string='Asignado a')

    # --- Lógica de Negocio ---
    
    @api.model
    def create(self, vals):
        # Secuencia automática (Extra 6)
        if vals.get('name', _('Nuevo')) == _('Nuevo'):
            vals['name'] = self.env['ir.sequence'].next_by_code('internal.request') or _('Nuevo')
        
        # Automatización simple (Punto 5)
        if vals.get('request_type') == 'it':
            # Ejemplo: asignar a un usuario específico o al manager del dpto
            vals['assigned_to'] = self.env.ref('base.user_admin').id 
            
        return super(InternalRequest, self).create(vals)

    def action_send(self):
        self.state = 'process'

    def action_approve(self):
        self.state = 'approved'

    def action_reject(self):
        self.state = 'rejected'