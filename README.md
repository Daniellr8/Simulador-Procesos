# Simulador-Procesos
Este Repositorio busca almacenar el codigo de la actvidad de la unidad 1 Saber 1 de Sistemas Operativos 2

Integrantes: Daniel Lopez, Andres Felipe Zapata
Materia: Sistemas Operativos 2 Grupo 100
1. Objetivos del Proyecto
El objetivo principal de este desarrollo es simular el comportamiento de un planificador de procesos de un Sistema Operativo de tiempo compartido. Específicamente, se busca:
Modelar el ciclo de vida de un proceso (Estados: Nuevo, Listo, Ejecución, Terminado).
Implementar y comparar dos algoritmos fundamentales de planificación: FIFO (First-In, First-Out) y SJF (Shortest Job First).
Visualizar en tiempo real el impacto de la ráfaga de CPU en el orden de finalización de las tareas.
2. Decisiones de Diseño y Lógica del Código
Para la construcción del simulador se optó por un enfoque de Programación Orientada a Objetos (POO) en Python, debido a las siguientes razones:
Clase Proceso: Encapsula los atributos críticos (PID, ráfaga de CPU y estado). Esto permite una escalabilidad futura (por ejemplo, añadir prioridades o tiempos de llegada).
Manejo de Estados: Se definieron constantes globales para los estados, asegurando que la transición (Nuevo  \rightarrow  Listo  \rightarrow  Ejecución  \rightarrow  Terminado) sea coherente y fácil de depurar.
Uso de la librería time: Se incorporó time.sleep() para emular el paso del tiempo real de la ráfaga de CPU, lo que permite observar la latencia de cada algoritmo durante la ejecución.
Generación Aleatoria: Se decidió generar ráfagas aleatorias (1 a 5 segundos) para simular un entorno de carga variable y observar cómo reaccionan los algoritmos a diferentes escenarios sin sesgos manuales.
3. Análisis de Algoritmos e Implementación
A. FIFO (First-In, First-Out)
Lógica: Los procesos se ejecutan estrictamente en el orden en que fueron creados (copia simple de la lista).
Observación: Es el algoritmo más sencillo de implementar pero presenta el riesgo del "efecto convoy": si un proceso largo llega primero, los procesos cortos quedan bloqueados innecesariamente.
B. SJF (Shortest Job First) - No Apropiativo
Lógica: El simulador utiliza la función sorted() con una clave lambda basada en el atributo rafaga.
Observación: Reorganiza la cola para ejecutar primero los procesos que requieren menos tiempo de CPU. Esto optimiza el tiempo de espera promedio.
4. Análisis Crítico y Desempeño (Conexión Teórica)
Desde la perspectiva del SIGET (Sistema de Gestión de Tareas/Procesos), la eficiencia se mide en la capacidad de respuesta y el aprovechamiento de recursos.
Comparativa de Eficiencia:  
En FIFO, si el proceso  P_1  tiene una ráfaga de 5s y  P_2  de 1s,  P_2  debe esperar 5s para iniciar.
En SJF, el simulador reordena automáticamente para que P_2 (1s) termine primero. Esto minimiza el Tiempo de Retorno (Turnaround Time) global.

Análisis Crítico: Aunque SJF es teóricamente óptimo para reducir el tiempo de espera, el código actual asume que conocemos la ráfaga de antemano (lo cual en sistemas reales es una estimación). Además, un flujo constante de procesos cortos podría causar inanición (starvation) de los procesos largos en SJF, un fenómeno que no ocurre en FIFO.
Propuesta de Mejora: Para un sistema más robusto, se podría implementar una versión Round Robin (RR) que añada un "quantum" de tiempo, permitiendo la multiprogramación real y evitando que un solo proceso monopolice la CPU.
5. Conclusiones y Reflexión Personal
Desafíos: El mayor reto fue abstraer el concepto de "estado de proceso" en una consola secuencial. La implementación de SJF mediante el ordenamiento de objetos demostró ser una solución elegante y eficiente en Python.
Aprendizajes: Esta práctica refuerza que no existe un algoritmo "perfecto". La elección depende del objetivo: si buscamos simplicidad, FIFO es ideal; si buscamos minimizar el tiempo de espera del usuario, SJF es superior. La simulación permite palpar conceptos teóricos como el bloqueo de procesos y la gestión de colas, fundamentales para entender la arquitectura de cualquier Sistema Operativo moderno.


