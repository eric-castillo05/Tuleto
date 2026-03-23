from fastapi import APIRouter, HTTPException

from database import get_db

router = APIRouter(prefix="/anomalias", tags=["anomalias"])


@router.get("/query")
async def get_production_anomalies():
    try:
        with get_db() as connection:
            with connection.cursor() as cursor:
                query = """
                SELECT 
                    pd.id_produccion,
                    pd.fecha AS Fecha,
                    e.nombre AS Empleado,
                    pr.nombre_producto AS Producto,
                    pd.cantidad_producida AS Cantidad_Producida,
                    TIMESTAMPDIFF(MINUTE, pd.hora_inicio, pd.hora_fin) AS Minutos_Totales,
                    ROUND((TIMESTAMPDIFF(MINUTE, pd.hora_inicio, pd.hora_fin) / pd.cantidad_producida), 2) AS Minutos_Por_Pieza
                FROM Producciones_Diarias pd
                JOIN Empleados e ON pd.id_empleado = e.id_empleado
                JOIN Productos pr ON pd.id_producto = pr.id_producto
                WHERE pd.cantidad_producida > 0 
                  AND pd.hora_inicio IS NOT NULL 
                  AND pd.hora_fin IS NOT NULL
                ORDER BY Minutos_Por_Pieza DESC
                LIMIT 100;
                """
                cursor.execute(query)
                results = cursor.fetchall()

                produccion_evaluada = []
                anomalias_count = 0

                for fila in results:
                    es_anomalia = fila["Minutos_Por_Pieza"] > 60
                    if es_anomalia:
                        anomalias_count += 1

                    produccion_evaluada.append({
                        "id": fila["id_produccion"],
                        "fecha": str(fila["Fecha"]),
                        "empleado": fila["Empleado"],
                        "producto": fila["Producto"],
                        "cantidad": fila["Cantidad_Producida"],
                        "tiempo_total": fila["Minutos_Totales"],
                        "minutos_pieza": fila["Minutos_Por_Pieza"],
                        "evaluacion": "ANOMALIA DETECTADA" if es_anomalia else "Tiempo Normal",
                        "status_color": "red" if es_anomalia else "green"
                    })

                return {
                    "data": produccion_evaluada,
                    "summary": {
                        "total_evaluados": len(produccion_evaluada),
                        "anomalias_detectadas": anomalias_count
                    },
                    "notifications": [
                        {
                            "id": 1,
                            "text": f"Análisis completado. Se encontraron {anomalias_count} anomalías.",
                            "time": "Ahora"
                        }
                    ]
                }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en DB remota: {str(e)}")