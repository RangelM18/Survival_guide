import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import font as tkfont

class AventuraProgramacionMovil:
    def __init__(self, root):
        self.root = root
        self.root.title("📱 Aventura en Programación Móvil - Sobrevive a la Materia")
        self.root.geometry("800x600")
        self.root.configure(bg="#2c3e50")
        
        # Variables de estado
        self.reglas_desbloqueado = False
        self.notas_desbloqueado = False
        self.skills_desbloqueado = False
        self.tiempo_desbloqueado = False
        
        # Contadores de preguntas correctas
        self.preguntas_correctas_reglas = 0
        self.preguntas_correctas_notas = 0
        self.preguntas_correctas_skills = 0
        self.preguntas_correctas_tiempo = 0
        
        # Variables para respuestas
        self.respuesta_reglas_1 = tk.StringVar()
        self.respuesta_reglas_2 = tk.StringVar()
        self.respuesta_notas_1 = tk.StringVar()
        self.respuesta_notas_2 = tk.StringVar()
        self.respuesta_skills_1 = tk.StringVar()
        self.respuesta_skills_2 = tk.StringVar()
        self.respuesta_tiempo_1 = tk.StringVar()
        self.respuesta_tiempo_2 = tk.StringVar()
        
        # Variables de compromiso
        self.compromiso_reglas = tk.BooleanVar()
        self.compromiso_notas = tk.BooleanVar()
        self.compromiso_skills = tk.BooleanVar()
        self.compromiso_tiempo = tk.BooleanVar()
        
        # Frame principal
        self.main_frame = tk.Frame(root, bg="#2c3e50")
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Barra de progreso
        self.progreso_frame = tk.Frame(self.main_frame, bg="#34495e")
        self.progreso_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.progreso_label = tk.Label(self.progreso_frame, text="📊 Tu Progreso:", 
                                        bg="#34495e", fg="white", font=("Arial", 12, "bold"))
        self.progreso_label.pack(pady=5)
        
        self.progreso_text = tk.Text(self.progreso_frame, height=6, width=50, 
                                      bg="#34495e", fg="white", font=("Arial", 10))
        self.progreso_text.pack(pady=5)
        self.actualizar_progreso()
        
        # Frame para contenido
        self.contenido_frame = tk.Frame(self.main_frame, bg="#ecf0f1")
        self.contenido_frame.pack(fill=tk.BOTH, expand=True)
        
        # Iniciar con la primera sección
        self.mostrar_reglas()
    
    def actualizar_progreso(self):
        self.progreso_text.delete(1.0, tk.END)
        self.progreso_text.insert(tk.END, "🏆 PROGRESO DE AVENTURA 🏆\n\n")
        
        if self.reglas_desbloqueado:
            self.progreso_text.insert(tk.END, "✅ Cámara de las Reglas\n", "completado")
        else:
            self.progreso_text.insert(tk.END, "🔒 Cámara de las Reglas\n", "pendiente")
            
        if self.notas_desbloqueado:
            self.progreso_text.insert(tk.END, "✅ Oráculo de las Notas\n", "completado")
        else:
            self.progreso_text.insert(tk.END, "🔒 Oráculo de las Notas\n", "pendiente")
            
        if self.skills_desbloqueado:
            self.progreso_text.insert(tk.END, "✅ Skills a Desbloquear\n", "completado")
        else:
            self.progreso_text.insert(tk.END, "🔒 Skills a Desbloquear\n", "pendiente")
            
        if self.tiempo_desbloqueado:
            self.progreso_text.insert(tk.END, "✅ Línea del Tiempo\n", "completado")
        else:
            self.progreso_text.insert(tk.END, "🔒 Línea del Tiempo\n", "pendiente")
        
        self.progreso_text.tag_config("completado", foreground="#2ecc71")
        self.progreso_text.tag_config("pendiente", foreground="#e74c3c")
        self.progreso_text.config(state=tk.DISABLED)
    
    def limpiar_contenido(self):
        for widget in self.contenido_frame.winfo_children():
            widget.destroy()
    
    def mostrar_reglas(self):
        self.limpiar_contenido()
        
        # Título
        titulo = tk.Label(self.contenido_frame, text="🏛️ CÁMARA DE LAS REGLAS", 
                          font=("Arial", 18, "bold"), bg="#ecf0f1", fg="#2c3e50")
        titulo.pack(pady=10)
        
        descripcion = tk.Label(self.contenido_frame, 
                               text="Bienvenido, estudiante. Aquí conocerás las reglas para sobrevivir...", 
                               font=("Arial", 11), bg="#ecf0f1", fg="#7f8c8d")
        descripcion.pack(pady=5)
        
        # Frame para reglas
        reglas_frame = tk.Frame(self.contenido_frame, bg="#ecf0f1")
        reglas_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Scrollbar para reglas
        scrollbar = tk.Scrollbar(reglas_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        reglas_text = tk.Text(reglas_frame, height=12, width=70, yscrollcommand=scrollbar.set,
                              font=("Arial", 9), bg="#fff", fg="#2c3e50")
        reglas_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=reglas_text.yview)
        
        reglas_content = """
        📜 REGLAS DE CONVIVENCIA Y ASISTENCIA:
        
        1. 80% de asistencia requerido para evaluación parcial
        2. 80% de trabajos en clase requerido
        3. 10 minutos de tolerancia (7:00 a.m. y 14:00 p.m.)
        4. Faltas justificadas por correo en 24 horas
        5. Solo recetas médicas y citatorios jurídicos
        6. Tareas SOLO en Classroom, no extemporáneas
        7. Usar correo institucional para Classroom
        8. PLAGIO o COPIA = reprobar asignatura
        9. Deshonestidad académica = reprobar parcial
        10. Indisciplina: 1ra llamada, 2do fuera, 3ro sin examen
        11. Dispositivos solo para actividades
        12. PROHIBIDO usar audífonos
        13. PROHIBIDO comer o tomar líquidos
        14. PROHIBIDO sentarse en mesas o columpiarse
        15. Seguimiento: Docente → Tutor → Coordinación → Dirección
        """
        
        reglas_text.insert(tk.END, reglas_content)
        reglas_text.config(state=tk.DISABLED)
        
        # Preguntas
        if self.preguntas_correctas_reglas < 2:
            preguntas_frame = tk.Frame(self.contenido_frame, bg="#ecf0f1")
            preguntas_frame.pack(fill=tk.BOTH, padx=20, pady=10)
            
            # Pregunta 1
            tk.Label(preguntas_frame, text="❓ PREGUNTA 1:", 
                    font=("Arial", 11, "bold"), bg="#ecf0f1", fg="#e74c3c").pack(anchor=tk.W)
            
            tk.Label(preguntas_frame, text="¿Qué porcentaje de asistencia se requiere para tener derecho a evaluación parcial?",
                    font=("Arial", 10), bg="#ecf0f1").pack(anchor=tk.W)
            
            opciones_reglas_1 = ["50%", "70%", "80%", "90%"]
            for opcion in opciones_reglas_1:
                tk.Radiobutton(preguntas_frame, text=opcion, variable=self.respuesta_reglas_1, 
                              value=opcion, bg="#ecf0f1", font=("Arial", 10)).pack(anchor=tk.W)
            
            tk.Button(preguntas_frame, text="Verificar Respuesta 1", 
                     command=self.verificar_reglas_p1, bg="#3498db", fg="white",
                     font=("Arial", 10, "bold"), cursor="hand2").pack(pady=5)
            
            # Separador
            tk.Frame(preguntas_frame, height=2, bg="#bdc3c7").pack(fill=tk.X, pady=10)
            
            # Pregunta 2
            tk.Label(preguntas_frame, text="❓ PREGUNTA 2:", 
                    font=("Arial", 11, "bold"), bg="#ecf0f1", fg="#e74c3c").pack(anchor=tk.W)
            
            tk.Label(preguntas_frame, text="¿Cuál es el plazo máximo para justificar una falta por correo institucional?",
                    font=("Arial", 10), bg="#ecf0f1").pack(anchor=tk.W)
            
            opciones_reglas_2 = ["12 horas", "24 horas", "48 horas", "72 horas"]
            for opcion in opciones_reglas_2:
                tk.Radiobutton(preguntas_frame, text=opcion, variable=self.respuesta_reglas_2, 
                              value=opcion, bg="#ecf0f1", font=("Arial", 10)).pack(anchor=tk.W)
            
            tk.Button(preguntas_frame, text="Verificar Respuesta 2", 
                     command=self.verificar_reglas_p2, bg="#3498db", fg="white",
                     font=("Arial", 10, "bold"), cursor="hand2").pack(pady=5)
        
        # Check de compromiso y botón continuar
        if self.preguntas_correctas_reglas >= 2:
            tk.Label(self.contenido_frame, text="🎉 ¡Has respondido correctamente las 2 preguntas!",
                    font=("Arial", 12, "bold"), bg="#ecf0f1", fg="#27ae60").pack(pady=10)
            
            tk.Checkbutton(self.contenido_frame, text="✅ Acepto y me comprometo a cumplir el reglamento",
                          variable=self.compromiso_reglas, bg="#ecf0f1", font=("Arial", 11)).pack(pady=5)
            
            tk.Button(self.contenido_frame, text="🚪 Salir de la Cámara y Desbloquear", 
                     command=self.desbloquear_reglas, bg="#27ae60", fg="white",
                     font=("Arial", 12, "bold"), cursor="hand2").pack(pady=10)
    
    def verificar_reglas_p1(self):
        if self.respuesta_reglas_1.get() == "80%":
            messagebox.showinfo("¡Correcto!", "✅ Respuesta correcta!", parent=self.root)
            self.preguntas_correctas_reglas += 1
            self.mostrar_reglas()
        else:
            messagebox.showerror("Incorrecto", "❌ Revisa la regla 1. La respuesta es 80%", parent=self.root)
    
    def verificar_reglas_p2(self):
        if self.respuesta_reglas_2.get() == "24 horas":
            messagebox.showinfo("¡Correcto!", "✅ Respuesta correcta!", parent=self.root)
            self.preguntas_correctas_reglas += 1
            self.mostrar_reglas()
        else:
            messagebox.showerror("Incorrecto", "❌ Revisa la regla 3. El plazo es 24 horas", parent=self.root)
    
    def desbloquear_reglas(self):
        if self.compromiso_reglas.get():
            self.reglas_desbloqueado = True
            self.actualizar_progreso()
            messagebox.showinfo("¡Desbloqueado!", "🏆 ¡Has desbloqueado la Cámara de las Reglas!\n\nAhora avanzas al Oráculo de las Notas.", parent=self.root)
            self.mostrar_notas()
        else:
            messagebox.showwarning("Compromiso requerido", "Debes marcar el check de compromiso para continuar", parent=self.root)
    
    # ==================== ORÁCULO DE LAS NOTAS ====================
    def mostrar_notas(self):
        self.limpiar_contenido()
        
        titulo = tk.Label(self.contenido_frame, text="🔮 ORÁCULO DE LAS NOTAS", 
                          font=("Arial", 18, "bold"), bg="#ecf0f1", fg="#2c3e50")
        titulo.pack(pady=10)
        
        # Frame para notas
        notas_frame = tk.Frame(self.contenido_frame, bg="#ecf0f1")
        notas_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        notas_text = tk.Text(notas_frame, height=6, width=70, font=("Arial", 10), bg="#fff")
        notas_text.insert(tk.END, """
        📊 ESTRUCTURA DE EVALUACIÓN:
        
        • Trabajos y tareas: 30%
        • Exámenes parciales: 30%
        • Proyecto final: 30%
        • Asistencia y participación: 10%
        
        Nota: Requieres 80% de asistencia y 80% de trabajos en clase
        """)
        notas_text.config(state=tk.DISABLED)
        notas_text.pack(fill=tk.BOTH, expand=True)
        
        if self.preguntas_correctas_notas < 2:
            preguntas_frame = tk.Frame(self.contenido_frame, bg="#ecf0f1")
            preguntas_frame.pack(fill=tk.BOTH, padx=20, pady=10)
            
            # Pregunta 1
            tk.Label(preguntas_frame, text="❓ PREGUNTA 1:", 
                    font=("Arial", 11, "bold"), bg="#ecf0f1", fg="#e74c3c").pack(anchor=tk.W)
            tk.Label(preguntas_frame, text="¿Qué porcentaje representa el proyecto final?",
                    font=("Arial", 10), bg="#ecf0f1").pack(anchor=tk.W)
            
            opciones_notas_1 = ["20%", "25%", "30%", "35%"]
            for opcion in opciones_notas_1:
                tk.Radiobutton(preguntas_frame, text=opcion, variable=self.respuesta_notas_1, 
                              value=opcion, bg="#ecf0f1").pack(anchor=tk.W)
            
            tk.Button(preguntas_frame, text="Verificar", command=self.verificar_notas_p1,
                     bg="#3498db", fg="white", font=("Arial", 10, "bold")).pack(pady=5)
            
            tk.Frame(preguntas_frame, height=2, bg="#bdc3c7").pack(fill=tk.X, pady=10)
            
            # Pregunta 2
            tk.Label(preguntas_frame, text="❓ PREGUNTA 2:", 
                    font=("Arial", 11, "bold"), bg="#ecf0f1", fg="#e74c3c").pack(anchor=tk.W)
            tk.Label(preguntas_frame, text="¿Qué porcentaje de trabajos en clase se requiere?",
                    font=("Arial", 10), bg="#ecf0f1").pack(anchor=tk.W)
            
            opciones_notas_2 = ["70%", "75%", "80%", "85%"]
            for opcion in opciones_notas_2:
                tk.Radiobutton(preguntas_frame, text=opcion, variable=self.respuesta_notas_2, 
                              value=opcion, bg="#ecf0f1").pack(anchor=tk.W)
            
            tk.Button(preguntas_frame, text="Verificar", command=self.verificar_notas_p2,
                     bg="#3498db", fg="white", font=("Arial", 10, "bold")).pack(pady=5)
        
        if self.preguntas_correctas_notas >= 2:
            tk.Label(self.contenido_frame, text="🎉 ¡Has comprendido el sistema de evaluación!",
                    font=("Arial", 12, "bold"), bg="#ecf0f1", fg="#27ae60").pack(pady=10)
            
            tk.Checkbutton(self.contenido_frame, text="✅ Me comprometo a esforzarme para cumplir los porcentajes",
                          variable=self.compromiso_notas, bg="#ecf0f1", font=("Arial", 11)).pack(pady=5)
            
            tk.Button(self.contenido_frame, text="🚪 Avanzar a Skills", 
                     command=self.desbloquear_notas, bg="#27ae60", fg="white",
                     font=("Arial", 12, "bold")).pack(pady=10)
    
    def verificar_notas_p1(self):
        if self.respuesta_notas_1.get() == "30%":
            messagebox.showinfo("¡Correcto!", "✅ Respuesta correcta!")
            self.preguntas_correctas_notas += 1
            self.mostrar_notas()
        else:
            messagebox.showerror("Incorrecto", "❌ El proyecto final vale 30%")
    
    def verificar_notas_p2(self):
        if self.respuesta_notas_2.get() == "80%":
            messagebox.showinfo("¡Correcto!", "✅ Respuesta correcta!")
            self.preguntas_correctas_notas += 1
            self.mostrar_notas()
        else:
            messagebox.showerror("Incorrecto", "❌ Se requiere 80% de trabajos en clase")
    
    def desbloquear_notas(self):
        if self.compromiso_notas.get():
            self.notas_desbloqueado = True
            self.actualizar_progreso()
            messagebox.showinfo("¡Desbloqueado!", "🏆 ¡Has desbloqueado el Oráculo de las Notas!\n\nAhora avanzas a Skills.")
            self.mostrar_skills()
        else:
            messagebox.showwarning("Compromiso requerido", "Debes marcar el check de compromiso")
    
    # ==================== SKILLS ====================
    def mostrar_skills(self):
        self.limpiar_contenido()
        
        titulo = tk.Label(self.contenido_frame, text="⚔️ SKILLS A DESBLOQUEAR", 
                          font=("Arial", 18, "bold"), bg="#ecf0f1", fg="#2c3e50")
        titulo.pack(pady=10)
        
        skills_frame = tk.Frame(self.contenido_frame, bg="#ecf0f1")
        skills_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        skills_text = tk.Text(skills_frame, height=8, width=70, font=("Arial", 10), bg="#fff")
        skills_text.insert(tk.END, """
        🎯 OBJETIVO GENERAL:
        Desarrollar aplicaciones móviles nativas multiplataforma usando Flutter, React Native o Kotlin
        
        🎯 OBJETIVOS PARTICULARES:
        1. Diseñar interfaces responsivas
        2. Implementar consumo de APIs REST
        3. Gestionar almacenamiento local
        4. Aplicar medidas de seguridad
        5. Publicar apps en tiendas oficiales
        """)
        skills_text.config(state=tk.DISABLED)
        skills_text.pack(fill=tk.BOTH, expand=True)
        
        if self.preguntas_correctas_skills < 2:
            preguntas_frame = tk.Frame(self.contenido_frame, bg="#ecf0f1")
            preguntas_frame.pack(fill=tk.BOTH, padx=20, pady=10)
            
            tk.Label(preguntas_frame, text="❓ PREGUNTA 1:", font=("Arial", 11, "bold"), bg="#ecf0f1", fg="#e74c3c").pack(anchor=tk.W)
            tk.Label(preguntas_frame, text="¿Cuál es un framework mencionado para desarrollo móvil?",
                    font=("Arial", 10), bg="#ecf0f1").pack(anchor=tk.W)
            
            opciones_skills_1 = ["Django", "Flutter", "Spring Boot", "Laravel"]
            for opcion in opciones_skills_1:
                tk.Radiobutton(preguntas_frame, text=opcion, variable=self.respuesta_skills_1, 
                              value=opcion, bg="#ecf0f1").pack(anchor=tk.W)
            
            tk.Button(preguntas_frame, text="Verificar", command=self.verificar_skills_p1,
                     bg="#3498db", fg="white", font=("Arial", 10, "bold")).pack(pady=5)
            
            tk.Frame(preguntas_frame, height=2, bg="#bdc3c7").pack(fill=tk.X, pady=10)
            
            tk.Label(preguntas_frame, text="❓ PREGUNTA 2:", font=("Arial", 11, "bold"), bg="#ecf0f1", fg="#e74c3c").pack(anchor=tk.W)
            tk.Label(preguntas_frame, text="¿Qué objetivo habla sobre tiendas oficiales?",
                    font=("Arial", 10), bg="#ecf0f1").pack(anchor=tk.W)
            
            opciones_skills_2 = ["Diseñar interfaces", "Consumir APIs", "Publicar aplicaciones", "Seguridad"]
            for opcion in opciones_skills_2:
                tk.Radiobutton(preguntas_frame, text=opcion, variable=self.respuesta_skills_2, 
                              value=opcion, bg="#ecf0f1").pack(anchor=tk.W)
            
            tk.Button(preguntas_frame, text="Verificar", command=self.verificar_skills_p2,
                     bg="#3498db", fg="white", font=("Arial", 10, "bold")).pack(pady=5)
        
        if self.preguntas_correctas_skills >= 2:
            tk.Label(self.contenido_frame, text="🎉 ¡Conoces los objetivos de la materia!",
                    font=("Arial", 12, "bold"), bg="#ecf0f1", fg="#27ae60").pack(pady=10)
            
            tk.Checkbutton(self.contenido_frame, text="✅ Me comprometo a alcanzar estos skills",
                          variable=self.compromiso_skills, bg="#ecf0f1", font=("Arial", 11)).pack(pady=5)
            
            tk.Button(self.contenido_frame, text="🚪 Avanzar a Línea del Tiempo", 
                     command=self.desbloquear_skills, bg="#27ae60", fg="white",
                     font=("Arial", 12, "bold")).pack(pady=10)
    
    def verificar_skills_p1(self):
        if self.respuesta_skills_1.get() == "Flutter":
            messagebox.showinfo("¡Correcto!", "✅ Respuesta correcta!")
            self.preguntas_correctas_skills += 1
            self.mostrar_skills()
        else:
            messagebox.showerror("Incorrecto", "❌ Flutter es uno de los frameworks mencionados")
    
    def verificar_skills_p2(self):
        if self.respuesta_skills_2.get() == "Publicar aplicaciones":
            messagebox.showinfo("¡Correcto!", "✅ Respuesta correcta!")
            self.preguntas_correctas_skills += 1
            self.mostrar_skills()
        else:
            messagebox.showerror("Incorrecto", "❌ El objetivo 5 es publicar aplicaciones")
    
    def desbloquear_skills(self):
        if self.compromiso_skills.get():
            self.skills_desbloqueado = True
            self.actualizar_progreso()
            messagebox.showinfo("¡Desbloqueado!", "🏆 ¡Has desbloqueado Skills!\n\nAhora avanzas a la Línea del Tiempo.")
            self.mostrar_tiempo()
        else:
            messagebox.showwarning("Compromiso requerido", "Debes marcar el check de compromiso")
    
    # ==================== LÍNEA DEL TIEMPO ====================
    def mostrar_tiempo(self):
        self.limpiar_contenido()
        
        titulo = tk.Label(self.contenido_frame, text="⏰ LÍNEA DEL TIEMPO", 
                          font=("Arial", 18, "bold"), bg="#ecf0f1", fg="#2c3e50")
        titulo.pack(pady=10)
        
        tiempo_frame = tk.Frame(self.contenido_frame, bg="#ecf0f1")
        tiempo_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        tiempo_text = tk.Text(tiempo_frame, height=10, width=70, font=("Arial", 10), bg="#fff")
        tiempo_text.insert(tk.END, """
        📅 FECHAS CLAVE DEL SEMESTRE:
        
        • Semana 1-2: Introducción y configuración
        • Semana 3: Entrega primer proyecto parcial
        • Semana 6: Examen parcial 1
        • Semana 9: Entrega segundo proyecto parcial
        • Semana 12: Examen parcial 2
        • Semana 15: Entrega de proyecto final
        • Semana 16: Exámenes finales
        • Semana 17: Entrega de calificaciones (asistencia OBLIGATORIA)
        """)
        tiempo_text.config(state=tk.DISABLED)
        tiempo_text.pack(fill=tk.BOTH, expand=True)
        
        if self.preguntas_correctas_tiempo < 2:
            preguntas_frame = tk.Frame(self.contenido_frame, bg="#ecf0f1")
            preguntas_frame.pack(fill=tk.BOTH, padx=20, pady=10)
            
            tk.Label(preguntas_frame, text="❓ PREGUNTA 1:", font=("Arial", 11, "bold"), bg="#ecf0f1", fg="#e74c3c").pack(anchor=tk.W)
            tk.Label(preguntas_frame, text="¿En qué semana se entrega el proyecto final?",
                    font=("Arial", 10), bg="#ecf0f1").pack(anchor=tk.W)
            
            opciones_tiempo_1 = ["Semana 13", "Semana 14", "Semana 15", "Semana 16"]
            for opcion in opciones_tiempo_1:
                tk.Radiobutton(preguntas_frame, text=opcion, variable=self.respuesta_tiempo_1, 
                              value=opcion, bg="#ecf0f1").pack(anchor=tk.W)
            
            tk.Button(preguntas_frame, text="Verificar", command=self.verificar_tiempo_p1,
                     bg="#3498db", fg="white", font=("Arial", 10, "bold")).pack(pady=5)
            
            tk.Frame(preguntas_frame, height=2, bg="#bdc3c7").pack(fill=tk.X, pady=10)
            
            tk.Label(preguntas_frame, text="❓ PREGUNTA 2:", font=("Arial", 11, "bold"), bg="#ecf0f1", fg="#e74c3c").pack(anchor=tk.W)
            tk.Label(preguntas_frame, text="¿En qué semana la asistencia es obligatoria?",
                    font=("Arial", 10), bg="#ecf0f1").pack(anchor=tk.W)
            
            opciones_tiempo_2 = ["Semana 15", "Semana 16", "Semana 17", "Semana 18"]
            for opcion in opciones_tiempo_2:
                tk.Radiobutton(preguntas_frame, text=opcion, variable=self.respuesta_tiempo_2, 
                              value=opcion, bg="#ecf0f1").pack(anchor=tk.W)
            
            tk.Button(preguntas_frame, text="Verificar", command=self.verificar_tiempo_p2,
                     bg="#3498db", fg="white", font=("Arial", 10, "bold")).pack(pady=5)
        
        if self.preguntas_correctas_tiempo >= 2:
            tk.Label(self.contenido_frame, text="🎉 ¡Has completado toda la aventura!",
                    font=("Arial", 14, "bold"), bg="#ecf0f1", fg="#27ae60").pack(pady=10)
            
            tk.Checkbutton(self.contenido_frame, text="✅ Me comprometo a seguir el cronograma",
                          variable=self.compromiso_tiempo, bg="#ecf0f1", font=("Arial", 11)).pack(pady=5)
            
            tk.Button(self.contenido_frame, text="🏆 COMPLETAR AVENTURA 🏆", 
                     command=self.completar_aventura, bg="#f39c12", fg="white",
                     font=("Arial", 14, "bold")).pack(pady=20)
    
    def verificar_tiempo_p1(self):
        if self.respuesta_tiempo_1.get() == "Semana 15":
            messagebox.showinfo("¡Correcto!", "✅ Respuesta correcta!")
            self.preguntas_correctas_tiempo += 1
            self.mostrar_tiempo()
        else:
            messagebox.showerror("Incorrecto", "❌ El proyecto final se entrega en semana 15")
    
    def verificar_tiempo_p2(self):
        if self.respuesta_tiempo_2.get() == "Semana 17":
            messagebox.showinfo("¡Correcto!", "✅ Respuesta correcta!")
            self.preguntas_correctas_tiempo += 1
            self.mostrar_tiempo()
        else:
            messagebox.showerror("Incorrecto", "❌ Es en semana 17")
    
    def completar_aventura(self):
        if self.compromiso_tiempo.get():
            self.tiempo_desbloqueado = True
            self.actualizar_progreso()
            
            # Ventana de felicitaciones
            felicitaciones = tk.Toplevel(self.root)
            felicitaciones.title("🏆 ¡FELICIDADES!")
            felicitaciones.geometry("500x300")
            felicitaciones.configure(bg="#2c3e50")
            
            tk.Label(felicitaciones, text="🏆 ¡HAS COMPLETADO LA AVENTURA! 🏆", 
                    font=("Arial", 16, "bold"), bg="#2c3e50", fg="#f1c40f").pack(pady=20)
            
            tk.Label(felicitaciones, text="Has sobrevivido a Programación Móvil", 
                    font=("Arial", 12), bg="#2c3e50", fg="white").pack(pady=10)
            
            tk.Label(felicitaciones, text="📱 Estás listo para comenzar la aventura real", 
                    font=("Arial", 11), bg="#2c3e50", fg="#3498db").pack(pady=10)
            
            tk.Button(felicitaciones, text="¡Gracias por jugar!", 
                     command=lambda: [felicitaciones.destroy(), self.reiniciar_aventura()],
                     bg="#27ae60", fg="white", font=("Arial", 12, "bold"), cursor="hand2").pack(pady=30)
        else:
            messagebox.showwarning("Compromiso requerido", "Debes marcar el check de compromiso para completar")
    
    def reiniciar_aventura(self):
        if messagebox.askyesno("Reiniciar", "¿Quieres comenzar una nueva aventura?"):
            # Reiniciar todas las variables
            self.reglas_desbloqueado = False
            self.notas_desbloqueado = False
            self.skills_desbloqueado = False
            self.tiempo_desbloqueado = False
            self.preguntas_correctas_reglas = 0
            self.preguntas_correctas_notas = 0
            self.preguntas_correctas_skills = 0
            self.preguntas_correctas_tiempo = 0
            self.compromiso_reglas.set(False)
            self.compromiso_notas.set(False)
            self.compromiso_skills.set(False)
            self.compromiso_tiempo.set(False)
            self.actualizar_progreso()
            self.mostrar_reglas()

if __name__ == "__main__":
    root = tk.Tk()
    app = AventuraProgramacionMovil(root)
    root.mainloop()