"""
Simulador Interactivo de Sistema de Tanques en Serie con Interacción
Autor: Sistema de Control
Descripción: Simula la dinámica de dos tanques conectados por tubo cerrado
<<<<<<< HEAD
             Layout corregido para evitar superposiciones.
=======
>>>>>>> 808d78e0f977ad40762367c8def6fcf614022f11
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
<<<<<<< HEAD
from matplotlib.widgets import Slider, Button, TextBox
=======
from matplotlib.widgets import Slider, Button
>>>>>>> 808d78e0f977ad40762367c8def6fcf614022f11
import matplotlib.gridspec as gridspec

# ============================================================================
# PARÁMETROS FÍSICOS DEL SISTEMA
# ============================================================================

class SistemaTanques:
    def __init__(self):
        # Constantes físicas
        self.rho = 1000.0  # kg/m³ - Densidad del agua
        self.g = 9.81      # m/s² - Gravedad
        
<<<<<<< HEAD
        # Parámetros del sistema (valores iniciales default)
        self.qi = 4.25e-6  # m³/s - Caudal de entrada
        self.A1 = 0.008941 # m² - Área del tanque 1
        self.A2 = 0.008941 # m² - Área del tanque 2
        self.R1 = 1.48e8   # Pa·s/m³ - Resistencia 1
        self.R2 = 1.35e8   # Pa·s/m³ - Resistencia 2
=======
        # Parámetros del sistema (valores iniciales)
        self.qi = 4.25e-6  # m³/s - Caudal de entrada
        self.A1 = 0.01     # m² - Área del tanque 1
        self.A2 = 0.01     # m² - Área del tanque 2
        self.R1 = 5.77e7   # Pa·s/m³ - Resistencia 1
        self.R2 = 1.38e8   # Pa·s/m³ - Resistencia 2
>>>>>>> 808d78e0f977ad40762367c8def6fcf614022f11
        
        # Condiciones iniciales
        self.h1_0 = 0.0    # m - Altura inicial tanque 1
        self.h2_0 = 0.0    # m - Altura inicial tanque 2
        
        # Tiempo de simulación
        self.t_final = 600  # segundos (10 minutos)
        self.n_points = 1000
        
    def ecuaciones_sistema(self, y, t):
<<<<<<< HEAD
        h1, h2 = y
        
        # Ecuación del Tanque 1: A1·(dh1/dt) = qi - q_interacción
        # q_interacción = (ρg/R1)·(h1 - h2)
        dh1_dt = (self.qi - (self.rho * self.g / self.R1) * (h1 - h2)) / self.A1
        
        # Ecuación del Tanque 2: A2·(dh2/dt) = q_interacción - q_salida
        # q_salida = (ρg/R2)·h2
=======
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
>>>>>>> 808d78e0f977ad40762367c8def6fcf614022f11
        dh2_dt = ((self.rho * self.g / self.R1) * (h1 - h2) - 
                  (self.rho * self.g / self.R2) * h2) / self.A2
        
        return [dh1_dt, dh2_dt]
    
    def simular(self):
<<<<<<< HEAD
        t = np.linspace(0, self.t_final, self.n_points)
        y0 = [self.h1_0, self.h2_0]
        solucion = odeint(self.ecuaciones_sistema, y0, t)
        return t, solucion[:, 0], solucion[:, 1]
    
    def calcular_estado_estacionario(self):
        h2_ss = (self.R2 * self.qi) / (self.rho * self.g)
        h1_ss = h2_ss * (1 + self.R1 / self.R2)
        return h1_ss, h2_ss
    
    def calcular_caudales(self, h1, h2):
        qm = (self.rho * self.g / self.R1) * (h1 - h2)
        qo = (self.rho * self.g / self.R2) * h2
        return qm, qo
    
    def calcular_constantes_tiempo(self):
        tau1 = self.A1 * self.R1 / (self.rho * self.g)
        tau2 = self.A2 * self.R2 / (self.rho * self.g)
=======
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
        
>>>>>>> 808d78e0f977ad40762367c8def6fcf614022f11
        return tau1, tau2

# ============================================================================
# INTERFAZ GRÁFICA INTERACTIVA
# ============================================================================

class SimuladorInteractivo:
    def __init__(self):
        self.sistema = SistemaTanques()
        self.setup_figura()
<<<<<<< HEAD
        self.crear_controles()
        self.actualizar_grafico(None)
        
    def setup_figura(self):
        self.fig = plt.figure(figsize=(15, 10))
        
        # --- AJUSTE DE LAYOUT ---
        # Aumentamos hspace (espacio vertical) de 0.4 a 0.6 para bajar los datos
        gs = gridspec.GridSpec(3, 2, height_ratios=[3, 1, 1.5], hspace=0.6, wspace=0.3)
        
        # Gráficos
        self.ax_alturas = self.fig.add_subplot(gs[0, :])
        self.ax_caudales = self.fig.add_subplot(gs[1, 0])
        self.ax_info = self.fig.add_subplot(gs[1, 1])
        self.ax_info.axis('off')
        
        # Estilos iniciales
        self.ax_alturas.grid(True, alpha=0.3)
        self.ax_caudales.grid(True, alpha=0.3)
        
    def crear_controles(self):
        """
        Crea Sliders y TextBoxes para entrada exacta
        """
        # --- Configuración de geometría de los controles ---
        
        # Columna Izquierda (qi, A1, A2)
        left_col_x = 0.08      # Movido un poco a la izquierda
        left_col_w_slider = 0.25
        left_col_w_text = 0.08
        
        # --- AJUSTE DE ESPACIADO HORIZONTAL ---
        # Aumentamos el gap de 0.02 a 0.12 para que el cuadro no pise los números del slider
        gap = 0.03       
        
        # Columna Derecha (R1, R2, Tiempo)
        # Movida más a la derecha (de 0.55 a 0.62) para evitar choques
        right_col_x = 0.62     
        
        # Alturas Y
        y_start = 0.16
        y_step = 0.04
        h_ctrl = 0.025
        
        bg_color = 'lightblue'

        # --- FUNCIONES AUXILIARES PARA CREAR PARES (SLIDER + TEXTBOX) ---
        def crear_par_control(label, unit_label, val_min, val_max, val_init, x_pos, y_pos):
            # Eje Slider
            ax_slider = plt.axes([x_pos, y_pos, left_col_w_slider, h_ctrl], facecolor=bg_color)
            
            # Eje TextBox (Desplazado por el gap aumentado)
            ax_text = plt.axes([x_pos + left_col_w_slider + gap, y_pos, left_col_w_text, h_ctrl])
            
            # Slider
            slider = Slider(ax_slider, label, val_min, val_max, valinit=val_init, valstep=(val_max-val_min)/100)
            
            # TextBox
            text_box = TextBox(ax_text, '', initial=str(round(val_init, 4)))
            
            return slider, text_box

        # 1. CAUDAL (qi) [mL/s]
        self.s_qi, self.t_qi = crear_par_control('qᵢ (mL/s)', 'mL/s', 1.0, 10.0, self.sistema.qi*1e6, left_col_x, y_start)
        
        # 2. AREA 1 (A1) [cm²]
        self.s_A1, self.t_A1 = crear_par_control('A₁ (cm²)', 'cm²', 10.0, 200.0, self.sistema.A1*1e4, left_col_x, y_start - y_step)
        
        # 3. AREA 2 (A2) [cm²]
        self.s_A2, self.t_A2 = crear_par_control('A₂ (cm²)', 'cm²', 10.0, 200.0, self.sistema.A2*1e4, left_col_x, y_start - 2*y_step)

        # 4. RESISTENCIA 1 (R1) [x10^7]
        self.s_R1, self.t_R1 = crear_par_control('R₁ (×10⁷)', '', 1.0, 30.0, self.sistema.R1/1e7, right_col_x, y_start)

        # 5. RESISTENCIA 2 (R2) [x10^7]
        self.s_R2, self.t_R2 = crear_par_control('R₂ (×10⁷)', '', 1.0, 30.0, self.sistema.R2/1e7, right_col_x, y_start - y_step)
        
        # 6. TIEMPO (min)
        self.s_time, self.t_time = crear_par_control('T (min)', '', 1.0, 30.0, self.sistema.t_final/60, right_col_x, y_start - 2*y_step)

        # --- CONEXIÓN DE EVENTOS ---
        
        # Cuando el SLIDER cambia -> Actualiza gráfico y texto
        def update_from_slider(val):
            # Actualizamos los textos para que coincidan con el slider
            self.t_qi.set_val(f"{self.s_qi.val:.2f}")
            self.t_A1.set_val(f"{self.s_A1.val:.2f}")
            self.t_A2.set_val(f"{self.s_A2.val:.2f}")
            self.t_R1.set_val(f"{self.s_R1.val:.2f}")
            self.t_R2.set_val(f"{self.s_R2.val:.2f}")
            self.t_time.set_val(f"{self.s_time.val:.1f}")
            self.actualizar_grafico(None)

        self.s_qi.on_changed(update_from_slider)
        self.s_A1.on_changed(update_from_slider)
        self.s_A2.on_changed(update_from_slider)
        self.s_R1.on_changed(update_from_slider)
        self.s_R2.on_changed(update_from_slider)
        self.s_time.on_changed(update_from_slider)

        # Cuando el TEXTO cambia -> Mueve el slider y actualiza gráfico
        def submit_text(text):
            try:
                # Forzamos actualización manual para asegurar que se use el valor exacto del texto
                self.actualizar_grafico(None) 
            except ValueError:
                pass # Ignorar texto no numérico

        # Vinculamos todos los text boxes
        self.t_qi.on_submit(submit_text)
        self.t_A1.on_submit(submit_text)
        self.t_A2.on_submit(submit_text)
        self.t_R1.on_submit(submit_text)
        self.t_R2.on_submit(submit_text)
        self.t_time.on_submit(submit_text)
        
        # Botón RESET
        ax_reset = plt.axes([0.45, 0.02, 0.1, 0.03])
        self.btn_reset = Button(ax_reset, 'Reset', color='lightcoral')
        self.btn_reset.on_clicked(self.reset_parametros)

    def obtener_valores_actuales(self):
        """Lee los valores de los cuadros de texto (prioridad) o sliders"""
        try:
            qi = float(self.t_qi.text) * 1e-6    # mL/s -> m³/s
            A1 = float(self.t_A1.text) * 1e-4    # cm² -> m²
            A2 = float(self.t_A2.text) * 1e-4    # cm² -> m²
            R1 = float(self.t_R1.text) * 1e7     # x10^7 -> Pa s/m³
            R2 = float(self.t_R2.text) * 1e7     # x10^7 -> Pa s/m³
            tf = float(self.t_time.text) * 60    # min -> s
            return qi, A1, A2, R1, R2, tf
        except ValueError:
            return self.sistema.qi, self.sistema.A1, self.sistema.A2, self.sistema.R1, self.sistema.R2, self.sistema.t_final

    def actualizar_grafico(self, val):
        # 1. Obtener valores exactos de los TextBoxes
        qi, A1, A2, R1, R2, tf = self.obtener_valores_actuales()
        
        # 2. Actualizar Física
        self.sistema.qi = qi
        self.sistema.A1 = A1
        self.sistema.A2 = A2
        self.sistema.R1 = R1
        self.sistema.R2 = R2
        self.sistema.t_final = tf
        
        # 3. Simular
        t, h1, h2 = self.sistema.simular()
        h1_ss, h2_ss = self.sistema.calcular_estado_estacionario()
        qm, qo = self.sistema.calcular_caudales(h1, h2)
        
        # 4. Plot Alturas
        self.ax_alturas.clear()
        self.ax_alturas.plot(t, h1 * 100, 'b-', linewidth=2, label='h₁(t)')
        self.ax_alturas.plot(t, h2 * 100, 'r-', linewidth=2, label='h₂(t)')
        self.ax_alturas.axhline(h1_ss * 100, color='b', linestyle=':', alpha=0.6, label=f'h1_ss={h1_ss*100:.1f}cm')
        self.ax_alturas.axhline(h2_ss * 100, color='r', linestyle=':', alpha=0.6, label=f'h2_ss={h2_ss*100:.1f}cm')
        self.ax_alturas.set_ylabel('Altura (cm)')
        self.ax_alturas.set_title('Dinámica del Sistema (Entrada Exacta)')
        self.ax_alturas.legend(loc='upper right')
        self.ax_alturas.grid(True, alpha=0.3)
        
        # 5. Plot Caudales
        self.ax_caudales.clear()
        self.ax_caudales.plot(t, qm * 1e6, 'g-', label='q_inter')
        self.ax_caudales.plot(t, qo * 1e6, 'm-', label='q_out')
        self.ax_caudales.axhline(self.sistema.qi * 1e6, color='k', linestyle='--', label='q_in')
        self.ax_caudales.set_ylabel('Caudal (mL/s)')
        self.ax_caudales.set_xlabel('Tiempo (s)')
        self.ax_caudales.legend(loc='best', fontsize=8)
        self.ax_caudales.grid(True, alpha=0.3)
        
        # 6. Actualizar Info
        self.actualizar_info(h1_ss, h2_ss)
        
        self.fig.canvas.draw_idle()
        
    def actualizar_info(self, h1_ss, h2_ss):
        self.ax_info.clear()
        self.ax_info.axis('off')
        
        tau1, tau2 = self.sistema.calcular_constantes_tiempo()
        t_95 = 3 * max(tau1, tau2)
        
        info_text = (
            f"DATOS DEL SISTEMA\n"
            f"------------------\n"
            f"Q_in : {self.sistema.qi*1e6:.2f} mL/s\n"
            f"R1   : {self.sistema.R1:.2e}\n"
            f"R2   : {self.sistema.R2:.2e}\n\n"
            f"ESTADO ESTACIONARIO\n"
            f"h1_ss: {h1_ss*100:.2f} cm\n"
            f"h2_ss: {h2_ss*100:.2f} cm\n"
            f"Tau_1: {tau1:.1f} s\n"
            f"T_95%: {t_95/60:.1f} min"
        )
        
        # Ajustamos ligeramente la posición del texto para centrarlo bien en su nueva ubicación
        self.ax_info.text(0.0, 0.5, info_text, fontsize=10, family='monospace', verticalalignment='center')

    def reset_parametros(self, event):
        # Restaurar valores iniciales en los sliders
        self.s_qi.reset()
        self.s_A1.reset()
        self.s_A2.reset()
        self.s_R1.reset()
        self.s_R2.reset()
        self.s_time.reset()

def main():
    print("Iniciando Simulador...")
    sim = SimuladorInteractivo()
    plt.show()

=======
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

>>>>>>> 808d78e0f977ad40762367c8def6fcf614022f11
if __name__ == "__main__":
    main()