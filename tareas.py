# tareas.py · Seguimiento del proyecto
# Completá con las tareas reales de tu equipo

pendientes = [
    # Agregá las tareas que tienen pendientes
    "Implementar validaciones de seguridad",
    "Terminar el frontend con Vite + React",
    "Integrar el frontend con el backend Django",
    "Ajustar estilos y diseño con Tailwind",
]




completadas = [
    # Agregá lo que ya terminaron
    "Configurar la base de datos MySQL",
    "Levantar el backend Django",
    "Definir la estructura inicial del proyecto",
]

en_progreso = [
    # Lo que están haciendo ahora mismo
    "Construir la interfaz del frontend",
    "Crear y probar validaciones",
    "Diseñar componentes y rutas para el frontend",
]

print("=" * 40)
print("SEGUIMIENTO DEL PROYECTO")
print("=" * 40)

print("\n✅ COMPLETADAS:")
for t in completadas:
    print(f"   ✅ {t}")

print("\n🔧 EN PROGRESO:")
for t in en_progreso:
    print(f"   🔧 {t}")

print("\n⬜ PENDIENTES:")
for t in pendientes:
    print(f"   ⬜ {t}")

print("\n" + "=" * 40)
print(f"Total tareas: {len(completadas) + len(en_progreso) + len(pendientes)}")
print(f"Completadas:  {len(completadas)}")
print(f"Pendientes:   {len(pendientes)}")
