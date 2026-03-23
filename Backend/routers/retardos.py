from fastapi import APIRouter, HTTPException, Query
from database import get_db

router = APIRouter(prefix="/retardos", tags=["retardos"])


@router.get("/query")
async def obtener_retardos(dias: int = Query(30, description="Días hacia atrás para el reporte")):
    try:
        with get_db() as connection:
            with connection.cursor() as cursor:
                query = """
                SELECT 
                    e.nombre AS Nombre, 
                    e.primer_apellido AS Apellido, 
                    CASE r.dia_semana_num 
                        WHEN 2 THEN 'Lunes' 
                        WHEN 3 THEN 'Martes' 
                        WHEN 4 THEN 'Miércoles' 
                        WHEN 5 THEN 'Jueves' 
                        WHEN 6 THEN 'Viernes' 
                        WHEN 7 THEN 'Sábado' 
                        WHEN 1 THEN 'Domingo' 
                    END AS Dia_Semana, 
                    COUNT(r.id_retardo) AS Total_Retardos, 
                    ROUND(AVG(r.minutos_retraso), 2) AS Promedio_Minutos 
                FROM Retardos r 
                JOIN Empleados e ON r.id_empleado = e.id_empleado 
                WHERE r.fecha >= DATE_SUB(CURDATE(), INTERVAL %s DAY) 
                GROUP BY e.id_empleado, e.nombre, e.primer_apellido, r.dia_semana_num 
                ORDER BY Total_Retardos DESC;
                """
                cursor.execute(query, (dias,))
                resultados = cursor.fetchall()

                total_retardos = sum([f['Total_Retardos'] for f in resultados]) if resultados else 0
                max_retraso = max([f['Promedio_Minutos'] for f in resultados]) if resultados else 0

                return {
                    "kpis": {
                        "total_global": total_retardos,
                        "promedio_maximo": max_retraso,
                        "periodo_dias": dias
                    },
                    "data": resultados,
                    "notifications": [
                        {
                            "id": 1,
                            "text": f"Reporte generado exitosamente para los últimos {dias} días.",
                            "time": "Recién"
                        }
                    ]
                }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en el servidor de base de datos: {str(e)}")