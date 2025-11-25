"""
Simulador Interactivo de Sistema de Tanques en Serie con Interacción
Autor: Sistema de Control
Descripción: Simula la dinámica de dos tanques conectados por tubo cerrado
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
from matplotlib.widgets import Slider, Button
import matplotlib.gridspec as gridspec

# ============================================================================
# PARÁMETROS FÍSICOS DEL SISTEMA
# ============================================================================

class SistemaTanques:
    def __init__(self):
        # Constantes físicas
        self.rho = 1000.0  # kg/m³ - Densidad del agua
        self.g = 9.81      # m/s² - Gravedad
        
        # Parámetros del sistema (valores iniciales)
        self.qi = 4.25e-6  # m³/s - Caudal de entrada
        self.A1 = 0.01     # m² - Área del tanque 1
        self.A2 = 0.01     # m² - Área del tanque 2
        self.R1 = 5.77e7   # Pa·s/m³ - Resistencia 1
        self.R2 = 1.38e8   # Pa·s/m³ - Resistencia 2
        
        # Condiciones iniciales
        self.h1_0 = 0.0    # m - Altura inicial tanque 1
        self.h2_0 = 0.0    # m - Altura inicial tanque 2
        
        # Tiempo de simulación
        self.t_final = 600  # segundos (10 minutos)
        self.n_points = 1000
        
    def ecuaciones_sistema(self, y, t):
        """
        Sistema de ecuaciones diferenciales acopladas
        y = [h1, h2]
        dy/dt = [dh1/dt, dh2/dt]
        """
        h1, h2 = y
        
        # Ecuación del Tanque 1
        # A1·(dh1/dt) = qi - (ρg/R1)·(h1 - h2)
        dh1_dt = (self.qi - (self.rho * self.g / self.R1) * (h1 - h2)) / self.A1
        
        # Ecuación del Tanque 2
        # A2·(dh2/dt) = (ρg/R1)·(h1 - h2) - (ρg/R2)·h2
        dh2_dt = ((self.rho * self.g / self.R1) * (h1 - h2) - 
                  (self.rho * self.g / self.R2) * h2) / self.A2
        
        return [dh1_dt, dh2_dt]
    
    def simular(self):
        """
        Ejecuta la simulación del sistema
        """
        # Vector de tiempo
        t = np.linspace(0, self.t_final, self.n_points)
        
        # Condiciones iniciales
        y0 = [self.h1_0, self.h2_0]
        
        # Resolver el sistema de EDOs
        solucion = odeint(self.ecuaciones_sistema, y0, t)
        
        h1 = solucion[:, 0]
        h2 = solucion[:, 1]
        
        return t, h1, h2
    
    def calcular_estado_estacionario(self):
        """
        Calcula las alturas en estado estacionario
        """
        # h2_ss = (R2 · qi) / (ρg)
        h2_ss = (self.R2 * self.qi) / (self.rho * self.g)
        
        # h1_ss = h2_ss · (1 + R1/R2)
        h1_ss = h2_ss * (1 + self.R1 / self.R2)
        
        return h1_ss, h2_ss
    
    def calcular_caudales(self, h1, h2):
        """
        Calcula los caudales en cada punto
        """
        # Caudal entre tanques
        qm = (self.rho * self.g / self.R1) * (h1 - h2)
        
        # Caudal de salida
        qo = (self.rho * self.g / self.R2) * h2
        
        return qm, qo
    
    def calcular_constantes_tiempo(self):
        """
        Calcula las constantes de tiempo aproximadas del sistema
        """
        tau1 = self.A1 * self.R1 / (self.rho * self.g)
        tau2 = self.A2 * self.R2 / (self.rho * self.g)
        
        return tau1, tau2

# ============================================================================
# INTERFAZ GRÁFICA INTERACTIVA
# ============================================================================

class SimuladorInteractivo:
    def __init__(self):
        self.sistema = SistemaTanques()
        self.setup_figura()
        self.crear_sliders()
        self.actualizar_grafico(None)
        
    def setup_figura(self):
        """
        Configura la figura y los ejes
        """
        self.fig = plt.figure(figsize=(14, 10))
        gs = gridspec.GridSpec(3, 2, height_ratios=[3, 1, 1], hspace=0.4, wspace=0.3)
        
        # Gráfico principal: h1(t) y h2(t)
        self.ax_alturas = self.fig.add_subplot(gs[0, :])
        self.ax_alturas.set_xlabel('Tiempo (s)', fontsize=11)
        self.ax_alturas.set_ylabel('Altura (m)', fontsize=11)
        self.ax_alturas.set_title('Dinámica del Sistema de Tanques con Interacción', 
                                   fontsize=14, fontweight='bold')
        self.ax_alturas.grid(True, alpha=0.3)
        
        # Gráfico de caudales
        self.ax_caudales = self.fig.add_subplot(gs[1, 0])
        self.ax_caudales.set_xlabel('Tiempo (s)', fontsize=10)
        self.ax_caudales.set_ylabel('Caudal (mL/s)', fontsize=10)
        self.ax_caudales.set_title('Caudales del Sistema', fontsize=11)
        self.ax_caudales.grid(True, alpha=0.3)
        
        # Información del sistema
        self.ax_info = self.fig.add_subplot(gs[1, 1])
        self.ax_info.axis('off')
        
        # Espacio para sliders
        self.ax_sliders = self.fig.add_subplot(gs[2, :])
        self.ax_sliders.axis('off')
        
    def crear_sliders(self):
        """
        Crea los sliders para ajustar parámetros
        """
        slider_color = 'lightblue'
        
        # Posiciones de los sliders [left, bottom, width, height]
        # Fila 1
        ax_qi = plt.axes([0.15, 0.14, 0.25, 0.02], facecolor=slider_color)
        ax_A1 = plt.axes([0.15, 0.10, 0.25, 0.02], facecolor=slider_color)
        ax_A2 = plt.axes([0.15, 0.06, 0.25, 0.02], facecolor=slider_color)
        
        # Fila 2
        ax_R1 = plt.axes([0.60, 0.14, 0.25, 0.02], facecolor=slider_color)
        ax_R2 = plt.axes([0.60, 0.10, 0.25, 0.02], facecolor=slider_color)
        ax_t = plt.axes([0.60, 0.06, 0.25, 0.02], facecolor=slider_color)
        
        # Crear sliders
        self.slider_qi = Slider(ax_qi, 'qᵢ (mL/s)', 1, 20, 
                                valinit=self.sistema.qi * 1e6, valstep=0.25)
        self.slider_A1 = Slider(ax_A1, 'A₁ (cm²)', 50, 500, 
                                valinit=self.sistema.A1 * 1e4, valstep=10)
        self.slider_A2 = Slider(ax_A2, 'A₂ (cm²)', 50, 500, 
                                valinit=self.sistema.A2 * 1e4, valstep=10)
        self.slider_R1 = Slider(ax_R1, 'R₁ (×10⁷)', 1, 20, 
                                valinit=self.sistema.R1 / 1e7, valstep=0.5)
        self.slider_R2 = Slider(ax_R2, 'R₂ (×10⁷)', 1, 30, 
                                valinit=self.sistema.R2 / 1e7, valstep=0.5)
        self.slider_t = Slider(ax_t, 'Tiempo (min)', 1, 20, 
                               valinit=self.sistema.t_final / 60, valstep=1)
        
        # Conectar sliders al evento de actualización
        self.slider_qi.on_changed(self.actualizar_grafico)
        self.slider_A1.on_changed(self.actualizar_grafico)
        self.slider_A2.on_changed(self.actualizar_grafico)
        self.slider_R1.on_changed(self.actualizar_grafico)
        self.slider_R2.on_changed(self.actualizar_grafico)
        self.slider_t.on_changed(self.actualizar_grafico)
        
        # Botón de reset
        ax_reset = plt.axes([0.45, 0.02, 0.1, 0.03])
        self.btn_reset = Button(ax_reset, 'Reset', color='lightcoral')
        self.btn_reset.on_clicked(self.reset_parametros)
        
    def actualizar_grafico(self, val):
        """
        Actualiza el gráfico con los nuevos parámetros
        """
        # Actualizar parámetros del sistema
        self.sistema.qi = self.slider_qi.val * 1e-6  # Convertir mL/s a m³/s
        self.sistema.A1 = self.slider_A1.val * 1e-4  # Convertir cm² a m²
        self.sistema.A2 = self.slider_A2.val * 1e-4  # Convertir cm² a m²
        self.sistema.R1 = self.slider_R1.val * 1e7   # Convertir a Pa·s/m³
        self.sistema.R2 = self.slider_R2.val * 1e7   # Convertir a Pa·s/m³
        self.sistema.t_final = self.slider_t.val * 60  # Convertir min a s
        
        # Simular
        t, h1, h2 = self.sistema.simular()
        
        # Calcular estado estacionario
        h1_ss, h2_ss = self.sistema.calcular_estado_estacionario()
        
        # Calcular caudales
        qm, qo = self.sistema.calcular_caudales(h1, h2)
        
        # Limpiar y actualizar gráfico de alturas
        self.ax_alturas.clear()
        self.ax_alturas.plot(t, h1 * 100, 'b-', linewidth=2, label='h₁(t) - Tanque 1')
        self.ax_alturas.plot(t, h2 * 100, 'r-', linewidth=2, label='h₂(t) - Tanque 2')
        self.ax_alturas.axhline(h1_ss * 100, color='b', linestyle='--', 
                                alpha=0.5, label=f'h₁,ss = {h1_ss*100:.2f} cm')
        self.ax_alturas.axhline(h2_ss * 100, color='r', linestyle='--', 
                                alpha=0.5, label=f'h₂,ss = {h2_ss*100:.2f} cm')
        self.ax_alturas.set_xlabel('Tiempo (s)', fontsize=11)
        self.ax_alturas.set_ylabel('Altura (cm)', fontsize=11)
        self.ax_alturas.set_title('Dinámica del Sistema de Tanques con Interacción', 
                                   fontsize=14, fontweight='bold')
        self.ax_alturas.legend(loc='best', fontsize=10)
        self.ax_alturas.grid(True, alpha=0.3)
        
        # Limpiar y actualizar gráfico de caudales
        self.ax_caudales.clear()
        self.ax_caudales.plot(t, qm * 1e6, 'g-', linewidth=1.5, label='qₘ (T1→T2)')
        self.ax_caudales.plot(t, qo * 1e6, 'm-', linewidth=1.5, label='qₒ (salida)')
        self.ax_caudales.axhline(self.sistema.qi * 1e6, color='k', 
                                 linestyle='--', alpha=0.5, label='qᵢ (entrada)')
        self.ax_caudales.set_xlabel('Tiempo (s)', fontsize=10)
        self.ax_caudales.set_ylabel('Caudal (mL/s)', fontsize=10)
        self.ax_caudales.set_title('Caudales del Sistema', fontsize=11)
        self.ax_caudales.legend(loc='best', fontsize=9)
        self.ax_caudales.grid(True, alpha=0.3)
        
        # Actualizar información del sistema
        self.actualizar_info(h1_ss, h2_ss)
        
        # Refrescar la figura
        self.fig.canvas.draw_idle()
        
    def actualizar_info(self, h1_ss, h2_ss):
        """
        Actualiza el panel de información
        """
        self.ax_info.clear()
        self.ax_info.axis('off')
        
        # Calcular constantes de tiempo
        tau1, tau2 = self.sistema.calcular_constantes_tiempo()
        
        # Calcular tiempo al 95% del estado estacionario (≈3τ)
        tau_equiv = max(tau1, tau2)  # Aproximación
        t_95 = 3 * tau_equiv
        
        info_text = f"""
        INFORMACIÓN DEL SISTEMA
        
        Estado Estacionario:
        • h₁,ss = {h1_ss*100:.2f} cm
        • h₂,ss = {h2_ss*100:.2f} cm
        • Δh = {(h1_ss-h2_ss)*100:.2f} cm
        
        Constantes de Tiempo:
        • τ₁ = {tau1:.1f} s
        • τ₂ = {tau2:.1f} s
        • t₉₅% ≈ {t_95:.1f} s ({t_95/60:.1f} min)
        
        Relación de Resistencias:
        • R₁/R₂ = {self.sistema.R1/self.sistema.R2:.3f}
        """
        
        self.ax_info.text(0.1, 0.5, info_text, fontsize=9, verticalalignment='center',
                         family='monospace', bbox=dict(boxstyle='round', 
                         facecolor='wheat', alpha=0.3))
        
    def reset_parametros(self, event):
        """
        Resetea los parámetros a valores iniciales
        """
        self.slider_qi.reset()
        self.slider_A1.reset()
        self.slider_A2.reset()
        self.slider_R1.reset()
        self.slider_R2.reset()
        self.slider_t.reset()

# ============================================================================
# FUNCIÓN PRINCIPAL
# ============================================================================

def main():
    """
    Función principal para ejecutar el simulador
    """
    print("=" * 70)
    print("SIMULADOR DE SISTEMA DE TANQUES EN SERIE CON INTERACCIÓN")
    print("=" * 70)
    print("\nInstrucciones:")
    print("• Usa los sliders para ajustar los parámetros del sistema")
    print("• qᵢ: Caudal de entrada (mL/s)")
    print("• A₁, A₂: Áreas de los tanques (cm²)")
    print("• R₁, R₂: Resistencias hidráulicas (×10⁷ Pa·s/m³)")
    print("• Tiempo: Duración de la simulación (minutos)")
    print("• Presiona 'Reset' para volver a los valores iniciales")
    print("\nCerrando la ventana finalizará el programa.")
    print("=" * 70)
    
    # Crear simulador interactivo
    simulador = SimuladorInteractivo()
    
    # Mostrar la figura
    plt.show()

# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == "__main__":
    main()