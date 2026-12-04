import mysql.connector

from Cliente import Cliente  # Ajusta el nombre si tu archivo se llama Cliente.py


class ClienteDAO:
    def abrir(self):
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="12345678",
            database="cajero_db"  # Cambia al nombre de tu base de datos
        )
        return conexion

    def alta(self, nombre, saldo):
        cone = self.abrir()
        try:
            cursor = cone.cursor()
            sql = "INSERT INTO clientes (nombre, saldo) VALUES (%s, %s)"
            datos = (nombre, saldo)
            cursor.execute(sql, datos)
            cone.commit()
            return cursor.lastrowid
        finally:
            cone.close()

    def recuperar_todos(self):
        cone = self.abrir()
        try:
            cursor = cone.cursor()
            sql = "SELECT id, nombre, saldo FROM clientes ORDER BY id ASC"
            cursor.execute(sql)
            filas = cursor.fetchall()
            return [Cliente(fila[1], fila[2], fila[0]) for fila in filas]
        finally:
            cone.close()

    def buscar_por_id(self, id_cliente):
        cone = self.abrir()
        try:
            cursor = cone.cursor()
            sql = "SELECT id, nombre, saldo FROM clientes WHERE id = %s"
            cursor.execute(sql, (id_cliente,))
            fila = cursor.fetchone()
            if fila:
                return Cliente(fila[1], fila[2], fila[0])
            return None
        finally:
            cone.close()

    def buscar_por_nombre(self, nombre):
        cone = self.abrir()
        try:
            cursor = cone.cursor()
            sql = "SELECT id, nombre, saldo FROM clientes WHERE LOWER(nombre) = LOWER(%s)"
            cursor.execute(sql, (nombre,))
            fila = cursor.fetchone()
            if fila:
                return Cliente(fila[1], fila[2], fila[0])
            return None
        finally:
            cone.close()

    def actualizar_nombre(self, id_cliente, nuevo_nombre):
        cone = self.abrir()
        try:
            cursor = cone.cursor()
            sql = "UPDATE clientes SET nombre = %s WHERE id = %s"
            cursor.execute(sql, (nuevo_nombre, id_cliente))
            cone.commit()
            return cursor.rowcount
        finally:
            cone.close()

    def actualizar_saldo(self, id_cliente, nuevo_saldo):
        cone = self.abrir()
        try:
            cursor = cone.cursor()
            sql = "UPDATE clientes SET saldo = %s WHERE id = %s"
            cursor.execute(sql, (nuevo_saldo, id_cliente))
            cone.commit()
            return cursor.rowcount
        finally:
            cone.close()

    def baja(self, id_cliente):
        cone = self.abrir()
        try:
            cursor = cone.cursor()
            sql = "DELETE FROM clientes WHERE id = %s"
            cursor.execute(sql, (id_cliente,))
            cone.commit()
            return cursor.rowcount
        finally:
            cone.close()

    def obtener_saldo_cajero(self, id_cajero=1):
        cone = self.abrir()
        try:
            cursor = cone.cursor()
            sql = "SELECT saldo_cajero FROM cajero WHERE id = %s"
            cursor.execute(sql, (id_cajero,))
            fila = cursor.fetchone()
            if fila:
                return fila[0]
            return None
        finally:
            cone.close()

    def registrar_movimiento(self, id_cliente, nuevo_saldo_cliente, nuevo_saldo_cajero, id_cajero=1):
        cone = self.abrir()
        try:
            cursor = cone.cursor()
            sql_cliente = "UPDATE clientes SET saldo = %s WHERE id = %s"
            cursor.execute(sql_cliente, (nuevo_saldo_cliente, id_cliente))
            if cursor.rowcount != 1:
                cone.rollback()
                return False

            sql_cajero = "UPDATE cajero SET saldo_cajero = %s WHERE id = %s"
            cursor.execute(sql_cajero, (nuevo_saldo_cajero, id_cajero))
            if cursor.rowcount != 1:
                cone.rollback()
                return False

            cone.commit()
            return True
        except Exception:
            cone.rollback()
            raise
        finally:
            cone.close()