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

        inputs = []
        if glfw.get_key(self.window, glfw.KEY_W) == glfw.PRESS:
            inputs.append("W")
        if glfw.get_key(self.window, glfw.KEY_A) == glfw.PRESS:
            inputs.append("A")
        if glfw.get_key(self.window, glfw.KEY_S) == glfw.PRESS:
            inputs.append("S")
        if glfw.get_key(self.window, glfw.KEY_D) == glfw.PRESS:
            inputs.append("D")
        if glfw.get_key(self.window, glfw.KEY_SPACE) == glfw.PRESS:
            inputs.append("SPACE")

        glClearColor(c0, c1, c2, c3)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        return inputs, time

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

    def ProcessFrame(self, inputs, time):
        obj = self.objects[0]
        all_obj= self.objects



        if "W" in inputs:
            obj.properties["velocity"][1] = obj.properties["dis"]
        if "S" in inputs:
            obj.properties["velocity"][1] = -obj.properties["dis"]
        if "A" in inputs:
            obj.properties["velocity"][0] = -obj.properties["dis"]
        if "D" in inputs:
            obj.properties["velocity"][0] = obj.properties["dis"]
        if "SPACE" in inputs:
            for i in range(10):
                obj_newProps= obj1Props.copy()
                obj_newProps["position"] =  np.array([0,0,0], dtype = np.float32)
                obj_newProps["velocity"] = np.array([np.random.uniform(-obj.properties["dis"],obj.properties["dis"]),np.random.uniform(-obj.properties["dis"],obj.properties["dis"]),0], dtype = np.float32)

                self.objects.append(Object(self.shaders[0], obj_newProps))
                
        
        for x in self.objects:
            pos= x.properties["position"]
            vel= x.properties["velocity"]
            if pos[0] > self.windowWidth/2 or pos[0] < -self.windowWidth/2:
                vel[0] = -vel[0]
            if pos[1] >= self.windowHeight/2 :
                vel[1] = -vel[1]
            if pos[1] <= -self.windowHeight/2 :
                vel[1] = 0
                vel[0] = 0
                pos[1] = -self.windowHeight/2
            gravity = np.array([0, -9.81, 0], dtype=np.float32)
            pos =pos+ vel * time["deltaTime"]
            vel = vel + gravity * time["deltaTime"]
            x.properties["velocity"] = vel
            x.properties["position"] = pos



        # Update camera matrices
        for shader in self.shaders:
            self.camera.Update(shader)

        # Draw objects
        for obj in self.objects:
            obj.Draw()

    def RenderLoop(self):
        while self.IsOpen():
            inputs, time = self.StartFrame(0.0, 0.0, 0.0, 1.0)
            self.ProcessFrame(inputs, time)
            self.EndFrame()

        self.Close()


if __name__ == "__main__":
    app = App(1000, 1000)
    app.RenderLoop()
