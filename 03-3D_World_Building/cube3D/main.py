import glfw
from OpenGL.GL import *
from OpenGL.GL.shaders import compileProgram, compileShader
import numpy as np
import pyrr

# -----------------------
# Window
# -----------------------

glfw.init()
window = glfw.create_window(600, 600, "3D Cube Teaching Demo", None, None)
glfw.make_context_current(window)

glEnable(GL_DEPTH_TEST)

# -----------------------
# Cube Vertices
# -----------------------

vertices = np.array([

    # Front face
    -0.5,  0.5,  0.5,
    -0.5, -0.5,  0.5,
     0.5, -0.5,  0.5,

    -0.5,  0.5,  0.5,
     0.5, -0.5,  0.5,
     0.5,  0.5,  0.5,

    # Back face
    -0.5,  0.5, -0.5,
    -0.5, -0.5, -0.5,
     0.5, -0.5, -0.5,

    -0.5,  0.5, -0.5,
     0.5, -0.5, -0.5,
     0.5,  0.5, -0.5,

    # Left face
    -0.5,  0.5,  0.5,
    -0.5, -0.5,  0.5,
    -0.5, -0.5, -0.5,

    -0.5,  0.5,  0.5,
    -0.5, -0.5, -0.5,
    -0.5,  0.5, -0.5,

    # Right face
     0.5,  0.5,  0.5,
     0.5, -0.5,  0.5,
     0.5, -0.5, -0.5,

     0.5,  0.5,  0.5,
     0.5, -0.5, -0.5,
     0.5,  0.5, -0.5,

    # Top face
    -0.5,  0.5,  0.5,
     0.5,  0.5,  0.5,
     0.5,  0.5, -0.5,

    -0.5,  0.5,  0.5,
     0.5,  0.5, -0.5,
    -0.5,  0.5, -0.5,

    # Bottom face
    -0.5, -0.5,  0.5,
     0.5, -0.5,  0.5,
     0.5, -0.5, -0.5,

    -0.5, -0.5,  0.5,
     0.5, -0.5, -0.5,
    -0.5, -0.5, -0.5

], dtype=np.float32)

# -----------------------
# Load Shaders
# -----------------------

vertex_shader = open("basic.vert").read()
fragment_shader = open("basic.frag").read()

shader = compileProgram(
    compileShader(vertex_shader, GL_VERTEX_SHADER),
    compileShader(fragment_shader, GL_FRAGMENT_SHADER)
)

# -----------------------
# Send Data
# -----------------------

VBO = glGenBuffers(1)
glBindBuffer(GL_ARRAY_BUFFER, VBO)
glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

glUseProgram(shader)

glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 0, None)
glEnableVertexAttribArray(0)

# -----------------------
# Projection Matrix
# -----------------------

projection = pyrr.matrix44.create_perspective_projection_matrix(
    60, 1.0, 0.1, 100
)

proj_loc = glGetUniformLocation(shader, "projection")
glUniformMatrix4fv(proj_loc, 1, GL_FALSE, projection)

# -----------------------
# Rotation Variable
# -----------------------

angle = 0.0

# -----------------------
# Render Loop
# -----------------------

while not glfw.window_should_close(window):

    glfw.poll_events()

    glClearColor(0.1, 0.1, 0.15, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    angle += 0.001

    angle_loc = glGetUniformLocation(shader, "angle")
    glUniform1f(angle_loc, angle)

    glDrawArrays(GL_TRIANGLES, 0, 36) 
    #36 because each side is formed by 2 triangles 
    # and as cube has 6 side ,
    # each side has 2 triangles 
    # so we have 
    # total 12 triangles in a cube and 36 vertices 


    glfw.swap_buffers(window)

glfw.terminate()



# Shapes → Triangles
#Faces → Geometry
#Rotation → 3D perception




