# Prototipo Virtual de Robot Minisumo en ROS 2 Humble

Este repositorio contiene el espacio de trabajo (`workspace`) para la modelación, configuración y simulación en entorno virtual de un robot de competencia **Mini Sumo** utilizando **ROS 2 Humble** y **Gazebo**.

El proyecto implementa un sistema de locomoción diferencial controlado mediante nodos dinámicos.

---

# Estado del Proyecto y Características

El desarrollo se enfoca en replicar de forma fidedigna las dinámicas físicas y de control de un robot de combate Mini Sumo dentro de un entorno controlado.

## Fases de Desarrollo

### 1. Modelado Cinemático y Entorno (Completado)

- **Diseño en URDF:**  
  Creación de la descripción estructural del robot (`minisumo.urdf`), definiendo chasis, ruedas, masas, inercias y propiedades físicas colisionales orientadas a la simulación física realista.

- **Configuración del Controlador:**  
  Implementación de parámetros de control para un sistema de tracción diferencial (`diff_drive.yaml`).

### 2. Sistemas de Control y Teleoperación (Estado Actual)

- **Mapeo de Actuadores:**  
  Configuración de los *plugins* de Gazebo para la respuesta inmediata a comandos de velocidad angular y lineal (`geometry_msgs/msg/Twist`).

- **Nodo de Teleoperación Custom:**  
  Desarrollo de un nodo ejecutable en Python (`keyboard_control.py`) para interactuar con el robot mediante el teclado, optimizando la respuesta frente a la latencia de simulación.

---

# Arquitectura del Workspace

La distribución del paquete sigue los estándares oficiales de desarrollo para sistemas embebidos y robóticos con ROS 2 empleando `ament_python`.

```text
minisumo_ws/
└── src/
    └── minisumo_robot/
        ├── package.xml
        ├── setup.py
        ├── resource/
        │   └── minisumo_robot
        ├── minisumo_robot/
        │   ├── __init__.py
        │   └── keyboard_control.py
        ├── launch/
        │   └── sim.launch.py
        ├── urdf/
        │   └── minisumo.urdf
        ├── config/
        │   └── diff_drive.yaml
        └── worlds/
            └── dohyo.world
```

---

# Instalación y Ejecución

## Requisitos Previos

- **Sistema Operativo:** Ubuntu 22.04 LTS
- **Middleware:** ROS 2 Humble
- **Simulador:** Gazebo

---

## Instrucciones de Despliegue

### Terminal 1

```bash
# Navegar a la raíz del workspace
cd ~/minisumo_ws

# Compilar el paquete
colcon build --packages-select minisumo_robot

# Cargar variables de entorno
source install/setup.bash

# Lanzar simulación
ros2 launch minisumo_robot sim.launch.py
```

### Terminal 2

```bash
# Cargar entorno ROS 2
source /opt/ros/humble/setup.bash

# Entrar al workspace
cd ~/minisumo_ws

# Cargar entorno del workspace
source install/setup.bash

# Ejecutar control por teclado
ros2 run minisumo_robot keyboard_control
```

---

# Próximos Hitos (Roadmap)

Con el fin de migrar el sistema desde un control manual hacia una plataforma completamente autónoma para competencia, se tienen planificadas las siguientes integraciones:

- [ ] **Fusión de Sensores:**  
  Incorporación de sensores infrarrojos para detección de la línea blanca del dohyo.

- [ ] **Sensores de Distancia:**  
  Adición de sensores ultrasónicos o ToF simulados para localización del oponente.

- [ ] **Máquina de Estados (FSM):**  
  Programación del comportamiento autónomo:
  - Buscar
  - Embestir
  - Evadir borde

- [ ] **Integración con ROS 2 Control:**  
  Migración hacia controladores más avanzados para simulación y hardware real.

---

# Tecnologías Utilizadas

- ROS 2 Humble
- Gazebo
- Python
- URDF
- RViz2
- colcon
- Ubuntu 22.04

---

# Autor

Desarrollado por César Flores, 5to ciclo en la Universidad Tecnológica del Perú - Lima Centro.
