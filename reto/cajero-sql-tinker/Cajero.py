from mysql.connector import Error
from clienteDAO import ClienteDAO


class Cajero:
    def __init__(self, saldo_cajero=5000, id_cajero=1):
        self.idCajero = id_cajero
        self.saldoCajero = saldo_cajero
        self.cliente_dao = ClienteDAO()
        try:
            saldo_bd = self.cliente_dao.obtener_saldo_cajero(self.idCajero)
            if saldo_bd is not None:
                self.saldoCajero = saldo_bd
        except Error:
            pass

    def recargarSaldoCajero(self):
        saldo_bd = self.cliente_dao.obtener_saldo_cajero(self.idCajero)
        if saldo_bd is not None:
            self.saldoCajero = saldo_bd
        return self.saldoCajero

    def listarClientes(self):
        return self.cliente_dao.recuperar_todos()

    def buscarCliente(self, nombre):
        nombre_limpio = nombre.strip()
        if not nombre_limpio:
            return None
        return self.cliente_dao.buscar_por_nombre(nombre_limpio)

    def buscarClientePorId(self, id_cliente):
        return self.cliente_dao.buscar_por_id(id_cliente)

    def crearCliente(self, nombre, saldo):
        nombre_limpio = nombre.strip()
        if not nombre_limpio:
            return False, "El nombre del cliente no puede estar vacío."
        if len(nombre_limpio) > 100:
            return False, "El nombre del cliente no puede superar los 100 caracteres."
        if saldo < 0:
            return False, "El saldo inicial no puede ser negativo."

        try:
            existente = self.cliente_dao.buscar_por_nombre(nombre_limpio)
            if existente is not None:
                return False, f"Ya existe un cliente llamado '{existente.nombre}'."

            nuevo_id = self.cliente_dao.alta(nombre_limpio, saldo)
            return True, f"Cliente '{nombre_limpio}' creado con ID {nuevo_id} y saldo {saldo}€."
        except Error as e:
            return False, f"Error de base de datos al crear cliente: {e}"

    def modificarNombreCliente(self, id_cliente, nuevo_nombre):
        nombre_limpio = nuevo_nombre.strip()
        if not nombre_limpio:
            return False, "El nuevo nombre no puede estar vacío."
        if len(nombre_limpio) > 100:
            return False, "El nombre del cliente no puede superar los 100 caracteres."

        try:
            cliente = self.cliente_dao.buscar_por_id(id_cliente)
            if cliente is None:
                return False, "No existe un cliente con ese ID."

            if cliente.nombre == nombre_limpio:
                return True, f"El cliente ya tiene el nombre '{nombre_limpio}'."

            existente = self.cliente_dao.buscar_por_nombre(nombre_limpio)
            if existente is not None and existente.id != id_cliente:
                return False, f"Ya existe otro cliente llamado '{existente.nombre}'."

            afectadas = self.cliente_dao.actualizar_nombre(id_cliente, nombre_limpio)
            if afectadas == 1:
                return True, f"Nombre actualizado de '{cliente.nombre}' a '{nombre_limpio}'."
            return False, "No se pudo actualizar el nombre del cliente."
        except Error as e:
            return False, f"Error de base de datos al modificar cliente: {e}"

    def eliminarCliente(self, id_cliente):
        try:
            cliente = self.cliente_dao.buscar_por_id(id_cliente)
            if cliente is None:
                return False, "No existe un cliente con ese ID."

            afectadas = self.cliente_dao.baja(id_cliente)
            if afectadas == 1:
                return True, f"Cliente '{cliente.nombre}' eliminado correctamente."
            return False, "No se pudo eliminar el cliente."
        except Error as e:
            return False, f"Error de base de datos al eliminar cliente: {e}"

    def _movimiento(self, cliente, cantidad, es_extraccion):
        accion = "extraer" if es_extraccion else "ingresar"
        if cliente is None:
            return False, "Debes seleccionar un cliente válido."
        if cantidad <= 0:
            return False, f"La cantidad a {accion} debe ser mayor que cero."

        try:
            cliente_bd = self.cliente_dao.buscar_por_id(cliente.id)
            if cliente_bd is None:
                return False, "El cliente seleccionado ya no existe en la base de datos."

            saldo_cajero_bd = self.cliente_dao.obtener_saldo_cajero(self.idCajero)
            if saldo_cajero_bd is None:
                return False, "No se encontró el registro del cajero en la base de datos."

            self.saldoCajero = saldo_cajero_bd
            if es_extraccion:
                if self.saldoCajero < cantidad:
                    return False, "No se puede realizar la operación debido a falta de efectivo en el cajero."
                if cliente_bd.saldo < cantidad:
                    return False, f"La cuenta del cliente tiene {cliente_bd.saldo}€, por lo que no se puede retirar {cantidad}€."
                cliente_bd.resSaldo(cantidad)
                nuevo_saldo_cajero = self.saldoCajero - cantidad
                mensaje_ok = f"Operación finalizada. Retirados {cantidad}€. Nuevo saldo: {cliente_bd.saldo}€"
            else:
                cliente_bd.addSaldo(cantidad)
                nuevo_saldo_cajero = self.saldoCajero + cantidad
                mensaje_ok = f"Se ha depositado {cantidad}€ en la cuenta de {cliente_bd.nombre}. Nuevo saldo: {cliente_bd.saldo}€"

            actualizado = self.cliente_dao.registrar_movimiento(
                cliente_bd.id, cliente_bd.saldo, nuevo_saldo_cajero, self.idCajero
            )
            if not actualizado:
                return False, "Error al actualizar el saldo en la base de datos."

            self.saldoCajero = nuevo_saldo_cajero
            cliente.saldo = cliente_bd.saldo
            return True, mensaje_ok
        except Error as e:
            return False, f"Error de base de datos al {accion} dinero: {e}"

    def ingresar(self, cliente, cantidad):
        return self._movimiento(cliente, cantidad, es_extraccion=False)

    def extraer(self, cliente, cantidad):
        return self._movimiento(cliente, cantidad, es_extraccion=True)

    def salir(self):
        return "Gracias por usar nuestro servicio"
