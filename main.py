import tkinter as tk
from tkinter import messagebox
import random
from PIL import Image, ImageTk
import os

class Guia_Supervivencia:
    def __init__(self, root):
        self.root = root
        self.root.title("📱 Guía de Supervivencia - Programación Móvil")
        self.root.geometry("1000x800")  # Más ancho para la barra lateral
        self.root.configure(bg="#1a1a2e")
        
        # ===== CARGAR IMÁGENES =====
        self.don_regla_tk = None
        
        # Ruta de la imagen de Don Regla
        ruta_don_regla = "C:/Users/pocoy/Desktop/UPQ/9/programacionMovil/1.Survival_guide/Don_Regla.png"
        
        try:
            if os.path.exists(ruta_don_regla):
                img = Image.open(ruta_don_regla)
                # Redimensionar para que ocupe buena parte de la barra lateral
                img = img.resize((250, 350))  # Más grande
                self.don_regla_tk = ImageTk.PhotoImage(img)
                print("✅ Imagen de Don Regla cargada")
            else:
                print(f"No se encontró: {ruta_don_regla}")
        except Exception as e:
            print(f"Error al cargar Don Regla: {e}")
        
        # ===== CREAR ESTRUCTURA DE DOS COLUMNAS =====
        # Frame principal que contendrá izquierda y derecha
        self.main_panelframe = tk.Frame(self.root, bg="#1a1a2e")
        self.main_panelframe.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Columna IZQUIERDA (Don Regla) - 30% del ancho
        self.frame_izquierdo = tk.Frame(self.main_panelframe, bg="#16213e", width=280)
        self.frame_izquierdo.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        self.frame_izquierdo.pack_propagate(False)  # Mantener tamaño fijo
        
        # Columna DERECHA (Contenido del juego) - 70% del ancho
        self.frame_derecho = tk.Frame(self.main_panelframe, bg="#e2e2e2")
        self.frame_derecho.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # ===== CONTENIDO DE LA BARRA LATERAL IZQUIERDA =====
        # Título de Don Regla
        tk.Label(self.frame_izquierdo, text="DON REGLA", 
                font=("Arial", 16, "bold"), bg="#16213e", fg="#e94560").pack(pady=20)
        
        # Imagen de Don Regla (grande)
        if self.don_regla_tk:
            self.label_imagen = tk.Label(self.frame_izquierdo, image=self.don_regla_tk, bg="#16213e")
            self.label_imagen.pack(pady=20)
        else:
            # Si no hay imagen, mostrar emoji grande
            self.label_imagen = tk.Label(self.frame_izquierdo, text="👿", 
                                        font=("Arial", 80), bg="#16213e", fg="#e94560")
            self.label_imagen.pack(pady=20)
        
        # Marco para mensajes de Don Regla (debajo de la imagen)
        self.frame_mensajes = tk.Frame(self.frame_izquierdo, bg="#0f3460", bd=3, relief=tk.RIDGE)
        self.frame_mensajes.pack(fill=tk.BOTH, expand=True, padx=15, pady=20)
        
        tk.Label(self.frame_mensajes, text="DON REGLA DICE:", 
                font=("Arial", 10, "bold"), bg="#0f3460", fg="#f1c40f").pack(pady=10)
        
        self.label_mensaje = tk.Label(self.frame_mensajes, text="¡Responde bien o serás humillado!",
                                       font=("Arial", 11, "italic"), bg="#0f3460", fg="white", 
                                       wraplength=220, justify=tk.CENTER)
        self.label_mensaje.pack(pady=20, padx=10, expand=True)
        
        # Barra de progreso en la parte inferior izquierda
        self.frame_progreso = tk.Frame(self.frame_izquierdo, bg="#0f3460")
        self.frame_progreso.pack(fill=tk.X, side=tk.BOTTOM, pady=20, padx=15)
        
        tk.Label(self.frame_progreso, text="PROGRESO", 
                font=("Arial", 10, "bold"), bg="#0f3460", fg="white").pack(pady=5)
        
        self.text_progreso = tk.Text(self.frame_progreso, height=6, width=25, 
                                      bg="#0f3460", fg="white", font=("Arial", 9))
        self.text_progreso.pack(pady=5)
        
        # ===== CONTENIDO DEL LADO DERECHO =====
        # Frame para el contenido dinámico
        self.frame_contenido = tk.Frame(self.frame_derecho, bg="#e2e2e2")
        self.frame_contenido.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Estado del juego
        self.etapa_actual = 0
        self.etapas = ["Reglas", "Notas", "Skills", "Tiempo"]
        self.etapas_desbloqueadas = [True, False, False, False]
        self.preguntas_acertadas = [0, 0, 0, 0]
        
        # Banco de preguntas
        self.preguntas = {
            "Reglas": [
                ("¿Qué porcentaje de asistencia se necesita?", "80%", ["70%", "75%", "80%", "85%"]),
                ("¿Cuántos minutos de tolerancia hay?", "10 minutos", ["5", "10", "15", "20"]),
                ("¿Plazo para justificar faltas?", "24 horas", ["12", "24", "48", "72"]),
                ("¿Qué justificantes se aceptan?", "Recetas médicas y citatorios", ["Solo recetas", "Solo citatorios", "Recetas médicas y citatorios", "Cualquier papel"]),
                ("¿Dónde se suben las tareas?", "Classroom", ["Correo", "Classroom", "WhatsApp", "USB"])
            ],
            "Notas": [
                ("¿Se aceptan tareas fuera de tiempo sin justificante?", "No", ["Sí", "No", "Tal vez", "Depende"]),
                ("¿Qué pasa con el plagio?", "Reprobar la materia", ["Amonestación", "Reprobar parcial", "Reprobar la materia", "Examen extra"]),
                ("¿3 incidencias de indisciplina?", "Sin derecho a examen", ["Expulsión", "Sin derecho a examen", "Multa", "Trabajo extra"]),
                ("¿Prohibido comer en clase?", "Sí", ["Sí", "No", "Solo bebidas", "Depende"]),
                ("¿Prohibido sentarse en mesas?", "Sí", ["Sí", "No", "Solo con permiso", "Depende"])
            ],
            "Skills": [
                ("¿Cuál es el objetivo principal de la materia?", "Apps móviles", ["Páginas web", "Apps móviles", "Bases de datos", "Videojuegos"]),
                ("¿Framework para móvil?", "Flutter", ["Django", "Flutter", "Laravel", "Spring"]),
            ],
            "Tiempo": [
                ("¿Semana del proyecto final?", "Semana 15", ["13", "14", "15", "16"]),
                ("¿Semana de calificaciones?", "Semana 17", ["15", "16", "17", "18"]),
                ("¿Primer proyecto parcial?", "Semana 3", ["2", "3", "4", "5"])
            ]
        }
        
        self.preguntas_actuales = self.seleccionar_preguntas()
        self.respuestas_var = []
        self.compromiso_var = tk.BooleanVar()
        
        self.actualizar_progreso()
        self.mostrar_etapa()
    
    def seleccionar_preguntas(self):
        seleccionadas = {}
        for etapa, preguntas in self.preguntas.items():
            seleccionadas[etapa] = random.sample(preguntas, min(2, len(preguntas)))
        return seleccionadas
    
    def actualizar_progreso(self):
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
        """Muestra mensaje de Don Regla en su burbuja"""
        self.label_mensaje.config(text=mensaje)
        color_burla = "#e94560" if es_burla else "#4ecdc4"
        self.label_mensaje.config(fg=color_burla)
    
    def limpiar_contenido(self):
        for widget in self.frame_contenido.winfo_children():
            widget.destroy()
    
    def mostrar_etapa(self):
        """Muestra la etapa actual en el lado derecho"""
        self.limpiar_contenido()
        
        etapa_nombre = self.etapas[self.etapa_actual]
        preguntas_etapa = self.preguntas_actuales[etapa_nombre]
        
        # Título de la etapa
        titulos = {
            "Reglas": "CÁMARA DE LAS REGLAS",
            "Notas": "ORÁCULO DE LAS NOTAS", 
            "Skills": "SKILLS A DESBLOQUEAR",
            "Tiempo": "LÍNEA DEL TIEMPO"
        }
        
        tk.Label(self.frame_contenido, text=titulos[etapa_nombre], 
                font=("Arial", 18, "bold"), bg="#e2e2e2", fg="#1a1a2e").pack(pady=15)
        
        # Mostrar resumen del contenido según etapa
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
        
        # Marco para el contenido
        frame_info = tk.Frame(self.frame_contenido, bg="#e2e2e2")
        frame_info.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Texto informativo
        txt_info = tk.Text(frame_info, height=6, width=60, font=("Arial", 10), bg="white")
        txt_info.insert(tk.END, contenido)
        txt_info.config(state=tk.DISABLED)
        txt_info.pack(pady=10, fill=tk.X)
        
        # Mostrar preguntas si no ha acertado 2
        if self.preguntas_acertadas[self.etapa_actual] < 2:
            tk.Label(frame_info, text="❓ RESponde las siguientes preguntas:", 
                    font=("Arial", 12, "bold"), bg="#e2e2e2", fg="#e94560").pack(pady=10, anchor=tk.W)
            
            self.respuestas_var = []
            
            for i, pregunta in enumerate(preguntas_etapa):
                frame_preg = tk.Frame(frame_info, bg="#e2e2e2", bd=2, relief=tk.GROOVE)
                frame_preg.pack(fill=tk.X, pady=10)
                
                tk.Label(frame_preg, text=f"PREGUNTA {i+1}", 
                        font=("Arial", 11, "bold"), bg="#e2e2e2", fg="#1a1a2e").pack(anchor=tk.W, padx=10, pady=5)
                
                tk.Label(frame_preg, text=pregunta[0], 
                        font=("Arial", 10), bg="#e2e2e2", wraplength=600).pack(anchor=tk.W, padx=10)
                
                var_respuesta = tk.StringVar()
                self.respuestas_var.append((var_respuesta, pregunta[1], pregunta[2]))
                
                for opcion in pregunta[2]:
                    tk.Radiobutton(frame_preg, text=opcion, variable=var_respuesta, 
                                  value=opcion, bg="#e2e2e2", font=("Arial", 9)).pack(anchor=tk.W, padx=30)
                
                btn = tk.Button(frame_preg, text="Verificar respuesta", 
                              command=lambda idx=i: self.verificar_respuesta(idx),
                              bg="#0f3460", fg="white", font=("Arial", 10, "bold"))
                btn.pack(pady=5, padx=10, anchor=tk.W)
        
        # Mostrar check y botón para avanzar
        if self.preguntas_acertadas[self.etapa_actual] >= 2:
            tk.Label(frame_info, text="🎉 ¡FELICITACIONES! Has superado esta etapa", 
                    font=("Arial", 13, "bold"), bg="#e2e2e2", fg="#4ecdc4").pack(pady=15)
            
            tk.Checkbutton(frame_info, text="✅ Acepto el compromiso para continuar",
                          variable=self.compromiso_var, bg="#e2e2e2", font=("Arial", 11)).pack(pady=5)
            
            tk.Button(frame_info, text="🚪 AVANZAR A LA SIGUIENTE ETAPA", 
                     command=self.avanzar_etapa, bg="#4ecdc4", fg="white",
                     font=("Arial", 13, "bold")).pack(pady=20)
    
    def verificar_respuesta(self, idx):
        """Verifica respuesta y muestra reacción de Don Regla"""
        respuesta_var, correcta, _ = self.respuestas_var[idx]
        
        if respuesta_var.get() == correcta:
            # Correcto
            mensajes = [
                "¡Wow! Sabes más de lo que pensaba",
                "Maldición... otra correcta",
                "Bien... pero no te confíes",
                "¡No puede ser! Acertaste"
            ]
            self.mostrar_mensaje(random.choice(mensajes), es_burla=False)
            self.preguntas_acertadas[self.etapa_actual] += 1
            self.mostrar_etapa()
        else:
            # Incorrecto - Burlas
            burlas = [
                "¡JAJAJA! Qué tonto",
                "Error... más equivocado no puedes estar",
                "¿Eso crees? Patético",
                "Mi abuela responde mejor",
                "Sigue intentando... pero no sirve de nada"
            ]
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
                self.mostrar_mensaje("Te dejo pasar... pero no bajes la guardia", es_burla=False)
            else:
                self.completar_juego()
        else:
            self.mostrar_mensaje("¡Debes aceptar el compromiso! ¿Tanto cuesta?", es_burla=True)
    
    def completar_juego(self):
        """Finaliza el juego"""
        self.limpiar_contenido()
        
        frame_final = tk.Frame(self.frame_contenido, bg="#e2e2e2")
        frame_final.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(frame_final, text="🏆 ¡VICTORIA! 🏆", 
                font=("Arial", 24, "bold"), bg="#e2e2e2", fg="#4ecdc4").pack(pady=40)
        
        tk.Label(frame_final, text="Has derrotado a Don Regla", 
                font=("Arial", 16), bg="#e2e2e2", fg="#1a1a2e").pack(pady=10)
        
        tk.Label(frame_final, text="📱 Estás listo para Programación Móvil", 
                font=("Arial", 14), bg="#e2e2e2", fg="#e94560").pack(pady=15)
        
        tk.Label(frame_final, text="Don Regla: 'Nos vemos en clase...'", 
                font=("Arial", 12, "italic"), bg="#e2e2e2", fg="#0f3460").pack(pady=20)
        
        tk.Button(frame_final, text="🔄 Jugar de nuevo", 
                 command=self.reiniciar, bg="#0f3460", fg="white",
                 font=("Arial", 12, "bold")).pack(pady=30)
    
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