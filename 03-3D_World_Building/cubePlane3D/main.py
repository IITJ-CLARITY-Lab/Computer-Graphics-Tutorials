import glfw
from OpenGL.GL import *
from OpenGL.GL.shaders import compileProgram, compileShader
import numpy as np
import pyrr

glfw.init()
window = glfw.create_window(1000, 1000, "3D World Demo", None, None)
glfw.make_context_current(window)

glEnable(GL_DEPTH_TEST)

# ---------------- PLANE ----------------

plane_vertices = np.array([

    -5, 0,  5,
     5, 0,  5,
     5, 0, -5,

    -5, 0,  5,
     5, 0, -5,
    -5, 0, -5

], dtype=np.float32)

# ---------------- CUBE ----------------

cube_vertices = np.array([

    -0.5, -0.5, -0.5,   0.5, -0.5, -0.5,   0.5, 0.5, -0.5,
     0.5, 0.5, -0.5,   -0.5, 0.5, -0.5,   -0.5,-0.5,-0.5,

    -0.5,-0.5, 0.5,    0.5,-0.5, 0.5,    0.5, 0.5, 0.5,
     0.5, 0.5, 0.5,   -0.5, 0.5, 0.5,   -0.5,-0.5, 0.5,

    -0.5, 0.5, 0.5,   -0.5, 0.5,-0.5,   -0.5,-0.5,-0.5,
    -0.5,-0.5,-0.5,   -0.5,-0.5, 0.5,   -0.5, 0.5, 0.5,

     0.5, 0.5, 0.5,    0.5, 0.5,-0.5,    0.5,-0.5,-0.5,
     0.5,-0.5,-0.5,    0.5,-0.5, 0.5,    0.5, 0.5, 0.5,

    -0.5,-0.5,-0.5,    0.5,-0.5,-0.5,    0.5,-0.5, 0.5,
     0.5,-0.5, 0.5,   -0.5,-0.5, 0.5,   -0.5,-0.5,-0.5,

    -0.5,0.5,-0.5,     0.5,0.5,-0.5,     0.5,0.5, 0.5,
     0.5,0.5, 0.5,    -0.5,0.5, 0.5,    -0.5,0.5,-0.5

], dtype=np.float32)

# ---------------- SHADERS ----------------

vertex_shader = open("basic.vert").read()
fragment_shader = open("basic.frag").read()

shader = compileProgram(
    compileShader(vertex_shader, GL_VERTEX_SHADER),
    compileShader(fragment_shader, GL_FRAGMENT_SHADER)
)

glUseProgram(shader)

# ---------------- VAO / VBO ----------------

planeVAO = glGenVertexArrays(1)
planeVBO = glGenBuffers(1)

glBindVertexArray(planeVAO)
glBindBuffer(GL_ARRAY_BUFFER, planeVBO)
glBufferData(GL_ARRAY_BUFFER, plane_vertices.nbytes, plane_vertices, GL_STATIC_DRAW)

glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 0, None)
glEnableVertexAttribArray(0)

cubeVAO = glGenVertexArrays(1)
cubeVBO = glGenBuffers(1)

glBindVertexArray(cubeVAO)
glBindBuffer(GL_ARRAY_BUFFER, cubeVBO)
glBufferData(GL_ARRAY_BUFFER, cube_vertices.nbytes, cube_vertices, GL_STATIC_DRAW)

glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 0, None)
glEnableVertexAttribArray(0)

# ---------------- PROJECTION ----------------

projection = pyrr.matrix44.create_perspective_projection_matrix(
    60, 1.0, 0.1, 100
)

proj_loc = glGetUniformLocation(shader, "projection")
glUniformMatrix4fv(proj_loc, 1, GL_FALSE, projection)

offset_loc = glGetUniformLocation(shader, "offset")
color_loc = glGetUniformLocation(shader, "cubeColor")

# ---------------- OBJECT POSITIONS ----------------

cube_positions = [
    [0, 0.5, 0],
    [2, 0.5, -2]
]

colors = [
    (1,0,0),
    (0,1,0)
]

# ---------------- LOOP ----------------

while not glfw.window_should_close(window):

    glfw.poll_events()

    glClearColor(0.1,0.1,0.15,1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # DRAW PLANE
    glBindVertexArray(planeVAO)

    glUniform3f(offset_loc, 0, -1, 0)
    glUniform3f(color_loc, 0.6,0.6,0.6)

    glDrawArrays(GL_TRIANGLES, 0, 6)

    # DRAW CUBES
    glBindVertexArray(cubeVAO)

    for i,pos in enumerate(cube_positions):

        glUniform3f(offset_loc, pos[0], pos[1], pos[2])
        glUniform3f(color_loc, *colors[i])

        glDrawArrays(GL_TRIANGLES, 0, 36)

    glfw.swap_buffers(window)

glfw.terminate()
