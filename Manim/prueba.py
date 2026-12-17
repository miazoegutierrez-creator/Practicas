from manim import *


class EjemploBasico(Scene):
    def construct(self):
        titulo = Text("Hola !!!", font_size=48)
        cuadrado = Square(side_length=2, color=BLUE)
        circulo = Circle(radius=1.1, color=GREEN)

        self.play(Write(titulo))
        self.wait(0.5)
        self.play(titulo.animate.to_edge(UP))

        self.play(Create(cuadrado))
        self.play(Transform(cuadrado, circulo,))
        self.wait(1)

#.\venv\Scripts\Activate.ps1 (para activar el venv)