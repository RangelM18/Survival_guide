import tkinter as tk
from tkinter import messagebox
import random

class Guia_Supervivencia:
    def __init__(self, root):
        self.root = root
        self.root.title("📱 Guía de Supervivencia - Programación Móvil")
        self.root.geometry("800x650")
        self.root.configure(bg="#1a1a2e")
        
        # ===== ESPACIO PARA IMÁGENES (opcional) =====
        # self.fondo_img = None  # Ruta de imagen de fondo
        # self.don_regla_img = None  # Ruta de imagen de Don Regla
        
        # Estado del juego
        self.etapa_actual = 0  # 0:reglas, 1:notas, 2:skills, 3:tiempo
        self.etapas = ["Reglas", "Notas", "Skills", "Tiempo"]
        self.etapas_desbloqueadas = [True, False, False, False]  # Primera desbloqueada
        self.preguntas_acertadas = [0, 0, 0, 0]  # Contador por etapa
        
        # Banco de preguntas por etapa
        self.preguntas = {
            "Reglas": [
                ("¿Qué porcentaje de asistencia se necesita?", "80%", ["70%", "75%", "80%", "85%"]),
                ("¿Cuántos minutos de tolerancia hay?", "10 minutos", ["5", "10", "15", "20"]),
                ("¿Plazo para justificar faltas?", "24 horas", ["12", "24", "48", "72"]),
                ("¿Qué justificantes se aceptan?", "Recetas médicas y citatorios", ["Solo recetas", "Solo citatorios", "Recetas y citatorios", "Cualquier papel"]),
                ("¿Dónde se suben las tareas?", "Classroom", ["Correo", "Classroom", "WhatsApp", "USB"])
            ],
            "Notas": [
                ("¿Se aceptan tareas fuera de tiempo sin justificante?", "No", ["Sí", "No", "Tal vez", "Depende"]),
                ("¿Qué pasa con el plagio?", "Reprobar la materia", ["Amonestación", "Reprobar parcial", "Reprobar materia", "Examen extra"]),
                ("¿3 incidencias de indisciplina?", "Sin derecho a examen", ["Expulsión", "Sin derecho a examen", "Multa", "Trabajo extra"]),
                ("¿Prohibido comer en clase?", "Sí", ["Sí", "No", "Solo bebidas", "Depende"]),
                ("¿Prohibido sentarse en mesas?", "Sí", ["Sí", "No", "Solo con permiso", "Depende"])
            ],
            "Skills": [
                ("¿Cuál es el objetivo principal?", "Apps móviles", ["Páginas web", "Apps móviles", "Bases de datos", "Videojuegos"]),
                ("¿Framework para móvil?", "Flutter", ["Django", "Flutter", "Laravel", "Spring"]),
                ("¿Objetivo de tiendas oficiales?", "Publicar apps", ["Diseñar", "Programar", "Publicar", "Probar"])
            ],
            "Tiempo": [
                ("¿Semana del proyecto final?", "Semana 15", ["13", "14", "15", "16"]),
                ("¿Semana de calificaciones?", "Semana 17", ["15", "16", "17", "18"]),
                ("¿Primer proyecto parcial?", "Semana 3", ["2", "3", "4", "5"])
            ]
        }
        
        # Preguntas seleccionadas para esta partida
        self.preguntas_actuales = self.seleccionar_preguntas()
        
        # Variables de respuesta
        self.respuestas_var = []
        self.compromiso_var = tk.BooleanVar()
        
        # UI
        self.crear_ui()
        self.mostrar_etapa()
    
    def seleccionar_preguntas(self):
        """Selecciona 2 preguntas aleatorias por etapa"""
        seleccionadas = {}
        for etapa, preguntas in self.preguntas.items():
            seleccionadas[etapa] = random.sample(preguntas, min(2, len(preguntas)))
        return seleccionadas
    
    def crear_ui(self):
        """Crea la interfaz"""
        # Frame superior (Don Regla)
        self.frame_don = tk.Frame(self.root, bg="#16213e", height=100)
        self.frame_don.pack(fill=tk.X, padx=10, pady=5)
        self.frame_don.pack_propagate(False)
        
        # ===== ESPACIO PARA IMAGEN =====
        self.label_don = tk.Label(self.frame_don, text="👿 DON REGLA 👿", 
                                   font=("Arial", 14, "bold"), bg="#16213e", fg="#e94560")
        self.label_don.pack(side=tk.LEFT, padx=20, pady=20)
        
        self.label_mensaje = tk.Label(self.frame_don, text="¡Responde bien o serás humillado!",
                                       font=("Arial", 11), bg="#16213e", fg="white", wraplength=500)
        self.label_mensaje.pack(side=tk.LEFT, padx=20, pady=20, expand=True)
        
        # Barra de progreso
        self.frame_progreso = tk.Frame(self.root, bg="#0f3460")
        self.frame_progreso.pack(fill=tk.X, padx=10, pady=5)
        
        self.label_progreso = tk.Label(self.frame_progreso, text="🏆 PROGRESO 🏆", 
                                        bg="#0f3460", fg="white", font=("Arial", 10, "bold"))
        self.label_progreso.pack(pady=5)
        
        self.text_progreso = tk.Text(self.frame_progreso, height=4, width=60, 
                                      bg="#0f3460", fg="white", font=("Arial", 9))
        self.text_progreso.pack(pady=5)
        self.actualizar_progreso()
        
        # Frame de contenido
        self.frame_contenido = tk.Frame(self.root, bg="#e2e2e2")
        self.frame_contenido.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def actualizar_progreso(self):
        """Actualiza la barra de progreso"""
        self.text_progreso.delete(1.0, tk.END)
        self.text_progreso.insert(tk.END, "\n")
        for i, etapa in enumerate(self.etapas):
            if self.etapas_desbloqueadas[i]:
                self.text_progreso.insert(tk.END, f"✅ {etapa}\n", "completado")
            else:
                self.text_progreso.insert(tk.END, f"🔒 {etapa}\n", "pendiente")
        
        self.text_progreso.tag_config("completado", foreground="#4ecdc4")
        self.text_progreso.tag_config("pendiente", foreground="#e94560")
        self.text_progreso.config(state=tk.DISABLED)
    
    def mostrar_mensaje(self, mensaje, es_burla=False):
        """Muestra mensaje de Don Regla"""
        self.label_mensaje.config(text=mensaje)
        color = "#e94560" if es_burla else "#4ecdc4"
        self.label_mensaje.config(fg=color)
        self.root.after(2000, lambda: self.label_mensaje.config(fg="white"))
    
    def limpiar_contenido(self):
        """Limpia el frame de contenido"""
        for widget in self.frame_contenido.winfo_children():
            widget.destroy()
    
    def mostrar_etapa(self):
        """Muestra la etapa actual"""
        self.limpiar_contenido()
        
        etapa_nombre = self.etapas[self.etapa_actual]
        preguntas_etapa = self.preguntas_actuales[etapa_nombre]
        
        # Título
        titulos = {
            "Reglas": "🏛️ CÁMARA DE LAS REGLAS",
            "Notas": "🔮 ORÁCULO DE LAS NOTAS", 
            "Skills": "⚔️ SKILLS A DESBLOQUEAR",
            "Tiempo": "⏰ LÍNEA DEL TIEMPO"
        }
        
        tk.Label(self.frame_contenido, text=titulos[etapa_nombre], 
                font=("Arial", 16, "bold"), bg="#e2e2e2", fg="#1a1a2e").pack(pady=10)
        
        # Mostrar contenido según etapa
        if etapa_nombre == "Reglas":
            contenido = """
            📜 REGLAS BÁSICAS:
            • 80% de asistencia obligatorio
            • 10 min de tolerancia
            • Faltas justificadas en 24h
            • Tareas en Classroom
            • Plagio = reprobación
            """
        elif etapa_nombre == "Notas":
            contenido = """
            📊 SANCIONES IMPORTANTES:
            • Plagio = reprobar materia
            • 3 faltas = sin examen
            • No comer en clase
            • No sentarse en mesas
            """
        elif etapa_nombre == "Skills":
            contenido = """
            🎯 OBJETIVOS:
            • Crear apps móviles
            • Usar Flutter/React Native
            • Publicar en tiendas
            """
        else:
            contenido = """
            📅 FECHAS CLAVE:
            • Semana 3: 1er proyecto
            • Semana 15: Proyecto final
            • Semana 17: Calificaciones
            """
        
        # Frame para contenido y preguntas
        frame_info = tk.Frame(self.frame_contenido, bg="#e2e2e2")
        frame_info.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Texto de información
        txt_info = tk.Text(frame_info, height=6, width=70, font=("Arial", 9), bg="white")
        txt_info.insert(tk.END, contenido)
        txt_info.config(state=tk.DISABLED)
        txt_info.pack(pady=10)
        
        # Mostrar preguntas si no ha acertado 2
        if self.preguntas_acertadas[self.etapa_actual] < 2:
            self.respuestas_var = []
            
            for i, pregunta in enumerate(preguntas_etapa):
                frame_preg = tk.Frame(frame_info, bg="#e2e2e2", bd=2, relief=tk.GROOVE)
                frame_preg.pack(fill=tk.X, pady=10)
                
                tk.Label(frame_preg, text=f"❓ PREGUNTA {i+1}", 
                        font=("Arial", 10, "bold"), bg="#e2e2e2", fg="#e94560").pack(anchor=tk.W, padx=10, pady=5)
                
                tk.Label(frame_preg, text=pregunta[0], 
                        font=("Arial", 10), bg="#e2e2e2", wraplength=700).pack(anchor=tk.W, padx=10)
                
                var_respuesta = tk.StringVar()
                self.respuestas_var.append((var_respuesta, pregunta[1], pregunta[2]))
                
                for opcion in pregunta[2]:
                    tk.Radiobutton(frame_preg, text=opcion, variable=var_respuesta, 
                                  value=opcion, bg="#e2e2e2").pack(anchor=tk.W, padx=30)
                
                btn = tk.Button(frame_preg, text="Verificar", 
                              command=lambda idx=i: self.verificar_respuesta(idx),
                              bg="#0f3460", fg="white", font=("Arial", 9, "bold"))
                btn.pack(pady=5, padx=10, anchor=tk.W)
        
        # Mostrar check y botón para avanzar
        if self.preguntas_acertadas[self.etapa_actual] >= 2:
            tk.Label(frame_info, text="🎉 ¡Correcto! Don Regla está molesto", 
                    font=("Arial", 11, "bold"), bg="#e2e2e2", fg="#4ecdc4").pack(pady=10)
            
            tk.Checkbutton(frame_info, text="✅ Acepto el compromiso para avanzar",
                          variable=self.compromiso_var, bg="#e2e2e2", font=("Arial", 10)).pack(pady=5)
            
            tk.Button(frame_info, text="🚪 Siguiente etapa", 
                     command=self.avanzar_etapa, bg="#4ecdc4", fg="white",
                     font=("Arial", 11, "bold")).pack(pady=10)
    
    def verificar_respuesta(self, idx):
        """Verifica respuesta y muestra reacción de Don Regla"""
        respuesta_var, correcta, _ = self.respuestas_var[idx]
        
        if respuesta_var.get() == correcta:
            # Correcto
            mensajes = ["¡Wow! Sabes más de lo que pensaba", "😡 Maldición... otra correcta", 
                       "Bien... pero no te confíes", "¡No puede ser! Acertaste"]
            self.mostrar_mensaje(random.choice(mensajes), es_burla=False)
            self.preguntas_acertadas[self.etapa_actual] += 1
            self.mostrar_etapa()
        else:
            # Incorrecto - Burlas
            burlas = ["¡JAJAJA! Qué tonto", "😏 Error... muy error", 
                     "¿Eso crees? Patético", "🤣 Mi abuela responde mejor",
                     "💀 Has fallado, Don Regla celebra", "Sigue intentando... pero no sirve de nada"]
            self.mostrar_mensaje(random.choice(burlas), es_burla=True)
    
    def avanzar_etapa(self):
        """Avanza a la siguiente etapa"""
        if self.compromiso_var.get():
            if self.etapa_actual < 3:
                self.etapa_actual += 1
                self.etapas_desbloqueadas[self.etapa_actual] = True
                self.compromiso_var.set(False)
                self.actualizar_progreso()
                self.mostrar_etapa()
                self.mostrar_mensaje("Te dejo pasar... pero no bajes la guardia 😈", es_burla=False)
            else:
                self.completar_juego()
        else:
            self.mostrar_mensaje("¡Debes aceptar el compromiso! ¿Tanto cuesta?", es_burla=True)
    
    def completar_juego(self):
        """Finaliza el juego"""
        self.limpiar_contenido()
        
        tk.Label(self.frame_contenido, text="🏆 ¡VICTORIA! 🏆", 
                font=("Arial", 20, "bold"), bg="#e2e2e2", fg="#4ecdc4").pack(pady=30)
        
        tk.Label(self.frame_contenido, text="Has derrotado a Don Regla", 
                font=("Arial", 14), bg="#e2e2e2").pack(pady=10)
        
        tk.Label(self.frame_contenido, text="📱 Estás listo para Programación Móvil", 
                font=("Arial", 12), bg="#e2e2e2", fg="#e94560").pack(pady=10)
        
        tk.Label(self.frame_contenido, text="Don Regla: 'Nos vemos en clase...'", 
                font=("Arial", 11, "italic"), bg="#e2e2e2").pack(pady=20)
        
        tk.Button(self.frame_contenido, text="🔄 Jugar de nuevo", 
                 command=self.reiniciar, bg="#0f3460", fg="white",
                 font=("Arial", 11, "bold")).pack(pady=20)
    
    def reiniciar(self):
        """Reinicia toda la aventura"""
        self.etapa_actual = 0
        self.etapas_desbloqueadas = [True, False, False, False]
        self.preguntas_acertadas = [0, 0, 0, 0]
        self.compromiso_var.set(False)
        self.preguntas_actuales = self.seleccionar_preguntas()
        self.actualizar_progreso()
        self.mostrar_etapa()
        self.mostrar_mensaje("¡Has vuelto! Esta vez serás destruido 😈", es_burla=True)


if __name__ == "__main__":
    root = tk.Tk()
    app = Guia_Supervivencia(root)
    root.mainloop()