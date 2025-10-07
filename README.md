# Cajero Automático en Python

Simulación de un cajero automático en consola que permite realizar operaciones bancarias básicas como ingresar dinero, retirar, transferir y actualizar datos del cliente. Ideal para practicar estructuras de control, manejo de diccionarios y entradas de usuario en Python.

---

## ✨ Características principales

- Verificación de cliente mediante clave (hasta 3 intentos).  
- Operaciones disponibles:
  - 💰 **Ingresar dinero** (consignación)  
  - 💵 **Retirar dinero** con control de fondos insuficientes  
  - 💸 **Transferir dinero** a otro cliente registrado  
  - 🧾 **Actualizar datos** (nombre, apellido o clave)  
- Control de errores y mensajes claros para el usuario.  
- Estructura basada en `match-case` (Python 3.10+).  

---

## 🧠 Lógica general del programa

El sistema parte de un diccionario llamado `clientes`, donde cada clave (número de 4 dígitos) representa a un cliente con su nombre, apellido y saldo:

```python
clientes = {
    1001: ["Carlos", "Gómez", 2500.50],
    1002: ["Ana", "Martínez", 1800.00],
    1003: ["Luis", "Pérez", 3200.75],
    1004: ["María", "Rodríguez", 500.00]
}
```

El programa solicita la clave hasta tres veces y, si es válida, permite seleccionar una transacción:

- Opción `1`: ingresar dinero  
- Opción `2`: retirar dinero (con máximo 3 intentos si no hay saldo suficiente)  
- Opción `3`: transferir a otro cliente  
- Opción `4`: actualizar datos personales  

Si el usuario agota los intentos de clave o fondos, se le muestra un mensaje de advertencia.

---

## 🧩 Requisitos

- Python **3.10 o superior** (por el uso de `match-case`)
- No requiere librerías externas

---

## 🚀 Cómo ejecutar

1. Clona o descarga el proyecto:  
   ```bash
   git clone https://github.com/USUARIO/cajero-python.git
   cd cajero-python
   ```

2. Ejecuta el script:
   ```bash
   python Cajero.py
   ```

3. Sigue las instrucciones en pantalla para realizar transacciones.

---

## 💡 Ejemplo de ejecución

```
Ingrese la clave (4 dígitos): 1001
✅ Bienvenido Carlos Gómez. Tu saldo es: $2500.50

Digite el número de la transacción que desea realizar
1. Ingresar Dinero
2. Retirar Dinero
3. Realizar transferencia
4. Actualizar datos
Opción: 2
💰 Ingresar Dinero a retirar: 500
💰 Retiro exitoso. Nuevo saldo: $2000.50
```

---

## 🧱 Estructura del proyecto

```
Cajero/
├─ Cajero.py
├─ README.md
├─ .gitignore
└─ LICENSE
```

---

## 🛠️ Mejoras futuras

- [ ] Convertir el código en un sistema con **clases** (`Cliente`, `Banco`, `Transacción`)  
- [ ] Añadir **persistencia** de datos (JSON o base de datos)  
- [ ] Interfaz gráfica con `tkinter` o CLI mejorada  
- [ ] Validaciones adicionales (valores negativos, formato de clave, etc.)

---

## 📄 Licencia

Este proyecto se distribuye bajo la licencia MIT. Puedes usarlo, modificarlo y compartirlo libremente.
