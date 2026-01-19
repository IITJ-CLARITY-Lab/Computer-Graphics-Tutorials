import numpy as np
import glfw
from OpenGL.GL import *

from graphics import VBO, IBO, VAO, Shader, Object, Camera
from assets.objects import obj1Props
from assets.shaders import objShaderSource


class App:
    def __init__(self, width, height):
        # ----------------------------------
        # Initialize GLFW
        # ----------------------------------
        if not glfw.init():
            raise RuntimeError("Failed to initialize GLFW")

        glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
        glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
        glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
        glfw.window_hint(glfw.OPENGL_FORWARD_COMPAT, GL_TRUE)

        self.windowWidth = width
        self.windowHeight = height

        self.window = glfw.create_window(
            width, height, "Demo", None, None
        )
        if not self.window:
            glfw.terminate()
            raise RuntimeError("GLFW window could not be created")

        glfw.set_window_pos(self.window, 450, 30)
        glfw.make_context_current(self.window)

        # ----------------------------------
        # OpenGL state
        # ----------------------------------
        glEnable(GL_DEPTH_TEST)
        glDepthFunc(GL_LESS)
        glViewport(0, 0, self.windowWidth, self.windowHeight)

        # ----------------------------------
        # REQUIRED FIX (Core Profile)
        # ----------------------------------
        # A VAO MUST be bound before shaders are compiled
        self.globalVAO = glGenVertexArrays(1)
        glBindVertexArray(self.globalVAO)

        # ----------------------------------
        # Timing
        # ----------------------------------
        self.prevTime = glfw.get_time()

        # ----------------------------------
        # Scene
        # ----------------------------------
        self.InitScene()

    def Close(self):
        glfw.terminate()

    def IsOpen(self):
        return not glfw.window_should_close(self.window)

    def StartFrame(self, c0, c1, c2, c3):
        currentTime = glfw.get_time()
        deltaTime = currentTime - self.prevTime
        self.prevTime = currentTime

        time = {
            "currentTime": currentTime,
            "deltaTime": deltaTime,
        }

        glfw.poll_events()


        glClearColor(c0, c1, c2, c3)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        return time

    def EndFrame(self):
        glfw.swap_buffers(self.window)

    def InitScene(self):
        # Camera
        self.camera = Camera(self.windowHeight, self.windowWidth)

        # Shader (SAFE now: VAO is already bound)
        self.shaders = [
            Shader(
                objShaderSource["vertex_shader"],
                objShaderSource["fragment_shader"],
            )
        ]

        # Object
        self.objects = [
            Object(self.shaders[0], obj1Props)
        ]

    def ProcessFrame(self, time):
        obj = self.objects[0]
        dt = time["deltaTime"]

        # --- params (tune) ---
        
        rot_speed = np.pi          # rad/sec rotation speed (pi rad/sec = 180 deg/sec)
        speed = 50.0              # pixels/sec movement speed
        # --- persistent direction state ---
        # create it once if not exists
        if not hasattr(self, "dir"):
            self.dir = 1           # +1 means moving right, -1 means moving left

        x = obj.properties["position"][0]
        half_w = self.windowWidth / 2.0

        # --- bounds reflect / oscillate ---
        if x >= half_w:
            self.dir = -1
        elif x <= -half_w:
            self.dir = 1

        # --- move ---
        obj.properties["position"][0] = x + self.dir * speed * dt

        # --- rotate based on direction ---
        # moving right -> clockwise => negative angle update
        # moving left  -> anti-clockwise => positive angle update
        obj.properties["rotation_z"] += (-self.dir) * rot_speed * dt


        # Update camera matrices
        for shader in self.shaders:
            self.camera.Update(shader)

        # Draw objects
        for obj in self.objects:
            obj.Draw()

    def RenderLoop(self):
        while self.IsOpen():
            time = self.StartFrame(0.0, 0.0, 0.0, 1.0)
            self.ProcessFrame( time)
            self.EndFrame()

        self.Close()


if __name__ == "__main__":
    app = App(1000, 1000)
    app.RenderLoop()
