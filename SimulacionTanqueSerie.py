"""
Simulador Interactivo de Sistema de Tanques en Serie con Interacción
Autor: Sistema de Control
Descripción: Simula la dinámica de dos tanques conectados por tubo cerrado
             Layout corregido para evitar superposiciones.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
from matplotlib.widgets import Slider, Button, TextBox
import matplotlib.gridspec as gridspec

# ============================================================================
# PARÁMETROS FÍSICOS DEL SISTEMA
# ============================================================================

class SistemaTanques:
    def __init__(self):
        # Constantes físicas
        self.rho = 1000.0  # kg/m³ - Densidad del agua
        self.g = 9.81      # m/s² - Gravedad
        
        # Parámetros del sistema (valores iniciales default)
        self.qi = 4.25e-6  # m³/s - Caudal de entrada
        self.A1 = 0.008941 # m² - Área del tanque 1
        self.A2 = 0.008941 # m² - Área del tanque 2
        self.R1 = 1.48e8   # Pa·s/m³ - Resistencia 1
        self.R2 = 1.35e8   # Pa·s/m³ - Resistencia 2
        
        # Condiciones iniciales
        self.h1_0 = 0.0    # m - Altura inicial tanque 1
        self.h2_0 = 0.0    # m - Altura inicial tanque 2
        
        # Tiempo de simulación
        self.t_final = 600  # segundos (10 minutos)
        self.n_points = 1000
        
    def ecuaciones_sistema(self, y, t):
        h1, h2 = y
        
        # Ecuación del Tanque 1: A1·(dh1/dt) = qi - q_interacción
        # q_interacción = (ρg/R1)·(h1 - h2)
        dh1_dt = (self.qi - (self.rho * self.g / self.R1) * (h1 - h2)) / self.A1
        
        # Ecuación del Tanque 2: A2·(dh2/dt) = q_interacción - q_salida
        # q_salida = (ρg/R2)·h2
        dh2_dt = ((self.rho * self.g / self.R1) * (h1 - h2) - 
                  (self.rho * self.g / self.R2) * h2) / self.A2
        
        return [dh1_dt, dh2_dt]
    
    def simular(self):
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
        return tau1, tau2

# ============================================================================
# INTERFAZ GRÁFICA INTERACTIVA
# ============================================================================

class SimuladorInteractivo:
    def __init__(self):
        self.sistema = SistemaTanques()
        self.setup_figura()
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

if __name__ == "__main__":
    main()