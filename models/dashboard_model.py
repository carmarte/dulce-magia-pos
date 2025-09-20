from database.db import get_connection

def get_summary_data():
    """
    Obtiene los datos de resumen para las tarjetas del dashboard.

    Returns:
        dict: Un diccionario con 'total_sales', 'total_cost', y 'total_products'.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # 1. Ventas Totales (simulado por ahora, ya que no hay lógica de ventas)
    # En un futuro, esto sería: SELECT SUM(total) FROM ventas
    # Por ahora, usaremos un valor de ejemplo.
    total_sales = 15750.50

    # 2. Costo Total del Inventario de Ingredientes
    cursor.execute("SELECT SUM(cantidad * costo_unitario) FROM ingredientes")
    total_cost_result = cursor.fetchone()
    total_cost = total_cost_result[0] if total_cost_result and total_cost_result[0] is not None else 0

    # 3. Cantidad total de postres en stock
    cursor.execute("SELECT SUM(cantidad) FROM postres")
    total_products_result = cursor.fetchone()
    total_products = total_products_result[0] if total_products_result and total_products_result[0] is not None else 0

    conn.close()

    return {
        "total_sales": total_sales,
        "total_cost": total_cost,
        "total_products": total_products
    }
