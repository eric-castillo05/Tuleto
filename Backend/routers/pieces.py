from fastapi import APIRouter, HTTPException
from database import get_db

router = APIRouter(prefix="/pieces", tags=["pieces"])

@router.get("/query")
async def get_pieces():
    try:
        with get_db() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT * FROM Piezas 
                    ORDER BY id_pieza ASC 
                    LIMIT 10
                """)
                piezas_db = cursor.fetchall()

                piezas_interfaz = [
                    {
                        "id": pieza["id_pieza"],
                        "type": pieza["tipo_pieza"].upper(),
                        "width": 50,
                        "height": 60,
                        "costo": pieza["costo_unitario"],
                        "tiempo_estimado": pieza["tiempo_estimado_minutos"],
                        "pago": pieza["pago_por_pieza"],
                    }
                    for pieza in piezas_db
                ]

                return {
                    "pieces": piezas_interfaz if piezas_interfaz else [
                        {"id": 0, "type": "RECTANGULO", "width": 40, "height": 70}
                    ],
                    "notifications": [
                        {"id": 1, "text": "Sistema en línea. Datos de MySQL obtenidos.", "time": "Recién"}
                    ]
                }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))