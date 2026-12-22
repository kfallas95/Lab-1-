###Laboratorio #2. Automatización inteligente de solicitudes de servicio y gestión de acuerdos de nivel de servicio (SLA)
    
    #1. Situación empresarial
    #La empresa ficticia TechServices LATAM ha logrado automatizar la clasificación inicial de solicitudes de sus clientes. 
    #Sin embargo, la gerencia ha identificado nuevos problemas en la atención y seguimiento de los casos.

    #Actualmente:
    #- Las solicitudes llegan desde diferentes departamentos y clientes.
    #- Los colaboradores deben identificar la categoría de cada solicitud.
    #- Las prioridades se asignan manualmente y, en ocasiones, de forma incorrecta.
    #- Algunas solicitudes se registran más de una vez.
    #- No existe un mecanismo automático para determinar los tiempos máximos de atención.
    #- Los casos urgentes pueden permanecer sin atender durante varias horas.
    #- La gerencia desconoce cuántas solicitudes incumplen los acuerdos de nivel de servicio (SLA).
    #El departamento de TI necesita desarrollar una segunda versión del sistema utilizando Python y asistentes de IA generativa, incorporando nuevas reglas de negocio, validaciones y mecanismos de seguimiento.

    #El departamento de TI ha solicitado desarrollar un programa sencillo en Python que permita automatizar estas tareas.

    #Objetivo del laboratorio
    #------------------------
    #Desarrollar un programa en Python que automatice la recepción, clasificación, priorización y seguimiento de 
    #solicitudes empresariales, incorporando reglas de negocio y cálculos de cumplimiento de SLA.

    #El sistema deberá procesar múltiples registros, detectar inconsistencias y generar información útil para la toma de decisiones.

    #Datos empresariales
    #-----------------------
    #La empresa trabaja con cuatro categorías de solicitudes:

    #Categoría	                    Departamento responsable	    SLA
    #---------------------           -------------------------       ---------
    #Soporte técnico	                Tecnología	                    4 horas
    #Solicitud de compra	            Proveeduría	                    24 horas
    #Reclamo	                        Servicio al cliente	            8 horas
    #Consulta general	            Atención al cliente	            48 horas

    #Los tiempos se medirán en horas transcurridas desde el registro de cada solicitud, sin descontar horarios no laborales.
    
    #Reglas adicionales
    #----------------------
    #1. Las solicitudes de soporte que afecten a más de 20 usuarios tendrán prioridad crítica.
    #2. Los reclamos relacionados con cobros tendrán prioridad alta.
    #3. Las compras superiores a ₡500 000 necesitarán aprobación de Gerencia.
    #4. Las solicitudes duplicadas deberán identificarse.
    #5. Las solicitudes sin descripción deberán registrarse como errores.
    #6. Los casos que superen el tiempo establecido por el SLA deberán marcarse como incumplidos.
    #7. Los casos que hayan consumido al menos el 80 % de su SLA, pero todavía estén dentro del plazo, deberán generar una alerta preventiva.
    #8. Las solicitudes inválidas no deberán detener el procesamiento de las demás.

    #DESARROLLO
    #----------------------
    #Se puede automatizar por reglas:
    #- Asignar departamentos: Segun la categoria de la solicitud
    #- Asignar SLAs: Segun categoria y departamento
    #- Prioridad: critica mas de 20 usuarios y alta si son cobros
    #- Aprobacion Gerencia: compras de mas de 500 mil
    #- Duplicados: Identificar unico
    #- Validacion: Rechazo si vienen sin datos
    #- Alerta preventiva: al consumir el 80% del SLA
    #- Incumplimientos: Si se superan los SLAs

    #Informacion adicional
    #- Fecha y hora de apertura
    #- Estado de la solicitud
    #- Fecha y hora de cierre
    #- Cantidad de usuarios afectados
    #- Descripcion detallada
   #- Monto de compra
    #- Id único
    #- Tipo de reclamo

    #Beneficios
    #- Reduccion de tiempos
   #- Menos errores
    #- Mejor cumplimiento del SLA
    #- Mayor productividad
    #- Trazabilidad

#DATOS DE ENTRADA
solicitudes = [
                  {
                    "id": "soporte",
                                        "tipo": "soporte",
                    "descripcion": "servidor principal fuera de servicio",
                    "usuarios_afectados": 35,
                    "horas_transcurridas": 5,
                    "monto": 0   
                  },
                  {
                                      "id": 101,
                                      "tipo": "compra",
                                      "descripcion": "compra de 10 computadoras",
                                      "usuarios_afectados": 0,
                                      "horas_transcurridas": 12,
                                      "monto": 850000  
                    }
            ]

CONFIGURACION = {
                  "soporte": {"departamento": "Tecnologia", "sla":4},
                  "compra": {"departamento": "Proveeduría", "sla":24},
                  "reclamo": {"departamento": "Servicio al cliente", "sla":8},
                  "consulta": {"departamento": "Atencion al cliente", "sla":48}
}
              
def determinar_prioridad(psolicitud):
    tipo = psolicitud["tipo"]

    if tipo == "soporte": 
        if psolicitud["usuarios_afectados"] > 20:
         return "Critica"
        return "media"
    
    if tipo == "reclamo":
        if "cobro" in psolicitud["descripcion"].lower():
            return "Alta"
        return "media"

    if tipo == "compra":
       return "media"
    return "baja"


def procesar_solicitudes(psolicitudes):
    resultados = []
    errores = []
    ids = set()

    for s in psolicitudes:
        identificador = s.get("id")
        descripcion = s.get("descripcion", "")
        tipo = s.get("tipo")

        if identificador is None or not str(descripcion).strip() or tipo not in CONFIGURACION:
            errores.append({"id": identificador, "error": "Datos imcompletos"})
            continue

        if identificador in ids:
            errores.append({"id": identificador, "error": "Solicitud duplicada"})
            continue

        ids.add(identificador)


        if tipo not in CONFIGURACION:
            errores.append({"id": identificador, "error": "Categoria desconocida"})
            continue

        horas = s.get("horas_transcurridas")
        usuario = s.get("usuarios_afectados")
        monto = s.get("monto")

        if (type (horas) not in (int, float)
            or type(usuario) is not int
            or type(monto) not in (int, float)
            or horas < 0
            or usuario < 0
            or monto < 0
        ):
            errores.append({"id": identificador, "error": "Valores numericos invalidos"})
            continue

        configuracion = CONFIGURACION[tipo]
        sla = configuracion["sla"]
        porcentaje = round((horas / sla) * 100, 2)

        if horas > sla:
            estado = "Incumplido"
        elif porcentaje >= 80:
            estado = "Alerta preventiva"
        else:
            estado = "Dentro del plazo"

        requiere_gerencia = (
            tipo == "compra" and monto > 500000
        )

        resultados.append({
            "id": identificador,
            "tipo": tipo,
            "departamento": configuracion["departamento"],
            "prioridad": determinar_prioridad(s),
            "sla": sla,
            "horas": horas,
            "consumo_sla": porcentaje,
            "estado_sla": estado,
            "requiere_gerencia": requiere_gerencia
        })

    return resultados, errores

resultados, errores = procesar_solicitudes(solicitudes)

print("\nResumen:")
print("procesadas:", len(resultados))
print("errores:", len(errores))
print("SLA Incumplidos:", sum(r["estado_sla"] == "Incumplido" for r in resultados))
print("Alertas preventivas:", sum(r["estado_sla"] == "Alerta preventiva" for r in resultados))