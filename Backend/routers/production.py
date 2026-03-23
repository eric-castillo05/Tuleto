from fastapi import APIRouter, HTTPException
import logging

from database import get_db
logger = logging.getLogger(__name__)
router = APIRouter(prefix="/production", tags=["production"])

@router.get("/query")
async def run_query():
    try:
        with get_db() as connection:
            with connection.cursor() as cursor:
                sql = """
                SELECT 
                    pd.fecha,
                    DAYOFWEEK(pd.fecha) AS dia_semana,
                    pd.id_empleado,
                    pd.id_producto,
                    p.id_tipo_producto,
                    pd.id_pieza,
                    pz.tiempo_estimado_minutos,
                    pz.pago_por_pieza,
                    COALESCE(um.horas_uso, 0) AS horas_maquina,
                    pd.cantidad_producida
                FROM Producciones_Diarias pd
                JOIN Productos p ON pd.id_producto = p.id_producto
                JOIN Piezas pz ON pd.id_pieza = pz.id_pieza
                LEFT JOIN Uso_Maquinarias um ON pd.id_produccion = um.id_produccion LIMIT 5;
                """
                cursor.execute(sql)
                return cursor.fetchall()
    except Exception as e:
        logger.error(f"Error en /query: {e}", exc_info=True)  # <-- esto
        raise HTTPException(status_code=500, detail=str(e))