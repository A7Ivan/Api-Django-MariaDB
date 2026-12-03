# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AdmCarrera(models.Model):
    car_id = models.AutoField(primary_key=True, db_comment='Id')
    car_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'adm_carrera'


class AdmDiaSemana(models.Model):
    diasem_id = models.AutoField(primary_key=True, db_comment='Id')
    diasem_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'adm_dia_semana'


class AdmEntregaTarea(models.Model):
    enttar_id = models.AutoField(primary_key=True, db_comment='Id')
    enttar_fkestudiante = models.ForeignKey('AdmEstudiante', models.DO_NOTHING, db_column='enttar_fkestudiante', db_comment='Estudiante')
    enttar_fechaentrega = models.DateField(db_column='enttar_fechaEntrega', db_comment='FechaEntrega')  # Field name made lowercase.
    enttar_calificacion = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Calificacion')
    enttar_fkestadotarea = models.ForeignKey('AdmEstadoTarea', models.DO_NOTHING, db_column='enttar_fkestadoTarea', db_comment='EstadoTarea')  # Field name made lowercase.
    enttar_fktarea = models.ForeignKey('AdmTarea', models.DO_NOTHING, db_column='enttar_fktarea', db_comment='Tarea')

    class Meta:
        managed = False
        db_table = 'adm_entrega_tarea'


class AdmEstadoTarea(models.Model):
    esttar_id = models.AutoField(primary_key=True, db_comment='Id')
    esttar_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'adm_estado_tarea'


class AdmEstudiante(models.Model):
    est_id = models.AutoField(primary_key=True, db_comment='Id')
    est_nombre = models.CharField(max_length=255, db_comment='Nombre')
    est_apellidopaterno = models.CharField(db_column='est_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    est_apellidomaterno = models.CharField(db_column='est_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.
    est_fkcarrera = models.ForeignKey(AdmCarrera, models.DO_NOTHING, db_column='est_fkcarrera', db_comment='Carrera')
    est_fksemestre = models.ForeignKey('AdmSemestre', models.DO_NOTHING, db_column='est_fksemestre', db_comment='Semestre')

    class Meta:
        managed = False
        db_table = 'adm_estudiante'


class AdmEstudianteMateria(models.Model):
    estmat_fkmateria = models.ForeignKey('AdmMateria', models.DO_NOTHING, db_column='estmat_fkmateria', db_comment='Materia')
    estmat_calificacion = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Calificacion')
    estmat_fkestudiante = models.ForeignKey(AdmEstudiante, models.DO_NOTHING, db_column='estmat_fkestudiante', db_comment='Estudiante')

    class Meta:
        managed = False
        db_table = 'adm_estudiante_materia'


class AdmHorario(models.Model):
    hor_id = models.AutoField(primary_key=True, db_comment='Id')
    hor_nombre = models.CharField(max_length=255, db_comment='Nombre')
    hor_horainicio = models.DateTimeField(db_column='hor_horaInicio', db_comment='HoraInicio')  # Field name made lowercase.
    hor_horafin = models.DateTimeField(db_column='hor_horaFin', db_comment='HoraFin')  # Field name made lowercase.
    hor_fkdiasemana = models.ForeignKey(AdmDiaSemana, models.DO_NOTHING, db_column='hor_fkdiaSemana', db_comment='DiaSemana')  # Field name made lowercase.
    hor_fksalon = models.ForeignKey('AdmSalon', models.DO_NOTHING, db_column='hor_fksalon', db_comment='Salon')

    class Meta:
        managed = False
        db_table = 'adm_horario'


class AdmMateria(models.Model):
    mat_id = models.AutoField(primary_key=True, db_comment='Id')
    mat_nombre = models.CharField(max_length=255, db_comment='Nombre')
    mat_fkprofesor = models.ForeignKey('AdmProfesor', models.DO_NOTHING, db_column='mat_fkprofesor', db_comment='Profesor')
    mat_fktipomateria = models.ForeignKey('AdmTipoMateria', models.DO_NOTHING, db_column='mat_fktipoMateria', db_comment='TipoMateria')  # Field name made lowercase.
    mat_fkhorario = models.ForeignKey(AdmHorario, models.DO_NOTHING, db_column='mat_fkhorario', db_comment='Horario')

    class Meta:
        managed = False
        db_table = 'adm_materia'


class AdmPrioridad(models.Model):
    pri_id = models.AutoField(primary_key=True, db_comment='Id')
    pri_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'adm_prioridad'


class AdmProfesor(models.Model):
    pro_id = models.AutoField(primary_key=True, db_comment='Id')
    pro_nombre = models.CharField(max_length=255, db_comment='Nombre')
    pro_apellidopaterno = models.CharField(db_column='pro_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    pro_apellidomaterno = models.CharField(db_column='pro_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'adm_profesor'


class AdmSalon(models.Model):
    sal_id = models.AutoField(primary_key=True, db_comment='Id')
    sal_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'adm_salon'


class AdmSemestre(models.Model):
    sem_id = models.AutoField(primary_key=True, db_comment='Id')
    sem_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'adm_semestre'


class AdmTarea(models.Model):
    tar_id = models.AutoField(primary_key=True, db_comment='Id')
    tar_fktipotarea = models.ForeignKey('AdmTipoTarea', models.DO_NOTHING, db_column='tar_fktipoTarea', db_comment='TipoTarea')  # Field name made lowercase.
    tar_fkmateria = models.ForeignKey(AdmMateria, models.DO_NOTHING, db_column='tar_fkmateria', db_comment='Materia')
    tar_fechalimite = models.DateField(db_column='tar_fechaLimite', db_comment='FechaLimite')  # Field name made lowercase.
    tar_descripciontarea = models.CharField(db_column='tar_descripcionTarea', max_length=255, db_comment='DescripcionTarea')  # Field name made lowercase.
    tar_fkestadotarea = models.ForeignKey(AdmEstadoTarea, models.DO_NOTHING, db_column='tar_fkestadoTarea', db_comment='EstadoTarea')  # Field name made lowercase.
    tar_fkprioridad = models.ForeignKey(AdmPrioridad, models.DO_NOTHING, db_column='tar_fkprioridad', db_comment='Prioridad')

    class Meta:
        managed = False
        db_table = 'adm_tarea'


class AdmTipoMateria(models.Model):
    tipmat_id = models.AutoField(primary_key=True, db_comment='Id')
    tipmat_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'adm_tipo_materia'


class AdmTipoTarea(models.Model):
    tiptar_id = models.AutoField(primary_key=True, db_comment='Id')
    tiptar_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'adm_tipo_tarea'
