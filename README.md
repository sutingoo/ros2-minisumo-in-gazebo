# Prototipo Virtual de Robot Minisumo en ROS 2 Humble

Este repositorio contiene el espacio de trabajo (`workspace`) para la modelación, configuración y simulación en entorno virtual de un robot de competencia **Mini Sumo** utilizando **ROS 2 Humble** y **Gazebo**. El proyecto implementa un sistema de locomoción diferencial controlado mediante nodos dinámicos.

---

## Estado del Proyecto y Características

El desarrollo se enfoca en replicar de forma fidedigna las dinámicas físicas y de control de un robot de combate Mini Sumo dentro de un entorno controlado.

### Fases de Desarrollo

#### 1. Modelado Cinemático y Entorno (Completado)
* **Diseño en URDF:** Creación de la descripción estructural del robot (`minisumo.urdf`), definiendo chasis, ruedas, masas, inercias y propiedades físicas colisionales orientadas a la simulación física realista.
* **Configuración del Controlador:** Implementación de parámetros de control para un sistema de tracción diferencial (`diff_drive.yaml`).

#### 2. Sistemas de Control y Teleoperación (Estado Actual)
* **Mapeo de Actuadores:** Configuración de los *plugins* de Gazebo para la respuesta inmediata a comandos de velocidad angular y lineal (`geometry_msgs/msg/Twist`).
* **Nodo de Teleoperación Custom:** Desarrollo de un nodo ejecutable en Python (`keyboard_control.py`) para interactuar con el robot mediante el teclado, optimizando la respuesta frente a la latencia de simulación.

---

## Arquitectura del Workspace

La distribución del paquete sigue los estándares oficiales de desarrollo para sistemas embebidos y robóticos con ROS 2 empleando `ament_python`:

```text
minisumo_ws/
└── src/
    └── minisumo_robot/
        ├── package.xml                 # Dependencias del paquete (rclpy, geometry_msgs, etc.)
        ├── setup.py                    # Configuración de scripts y puntos de entrada (entry_points)
        ├── resource/
        │   └── minisumo_robot
        ├── minisumo_robot/
        │   ├── __init__.py
        │   └── keyboard_control.py     # Nodo de control por teclado
        ├── launch/
        │   └── sim.launch.py           # Lanzador principal del entorno y spawn del robot
        ├── urdf/
        │   └── minisumo.urdf           # Modelo físico, visual y colisional del robot
        ├── config/
        │   └── diff_drive.yaml         # Configuración del controlador diferencial
        └── worlds/
            └── dohyo.world             # Archivo de entorno del anillo de sumo
``


## Instalación y Ejecución

Requisitos Previos

    Sistema Operativo: Ubuntu 22.04 LTS

    Middleware: ROS 2 Humble (Instalación Completa)

    Simulador: Gazebo

Instrucciones de Despliegue
Terminal1:
```bash
# Navegar a la raíz del espacio de trabajo
cd ~/minisumo_ws

# Compilar el paquete del minisumo
colcon build --packages-select minisumo_robot

# Registrar las variables de entorno del paquete
source install/setup.bash

# Lanzar el Gazebo y el robot minisumo
ros2 launch minisumo_robot sim.launch.py
``

Terminal2:
# Cargar el entorno general de ROS 2
source /opt/ros/humble/setup.bash
cd ~/minisumo_ws
source install/setup.bash

# Ejecutar el nodo de control por teclado
ros2 run minisumo_robot keyboard_control
