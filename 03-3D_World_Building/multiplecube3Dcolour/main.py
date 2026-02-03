import glfw
from OpenGL.GL import *
from OpenGL.GL.shaders import compileProgram, compileShader
import numpy as np
import pyrr

# ------------------------
# Create Window
# ------------------------

glfw.init()
window = glfw.create_window(1000, 1000, "3D Cube Movement Demo", None, None)
glfw.make_context_current(window)

# Enable depth so faces hide correctly
glEnable(GL_DEPTH_TEST)

# ------------------------
# Cube Vertices (ALL 6 Faces)
# ------------------------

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

# ------------------------
# Load Shaders
# ------------------------

vertex_shader = open("basic.vert").read()
fragment_shader = open("basic.frag").read()

shader = compileProgram(
    compileShader(vertex_shader, GL_VERTEX_SHADER),
    compileShader(fragment_shader, GL_FRAGMENT_SHADER)
)

# ------------------------
# Send Data To GPU
# ------------------------

VBO = glGenBuffers(1)
glBindBuffer(GL_ARRAY_BUFFER, VBO)
glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

glUseProgram(shader)

glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 0, None)
glEnableVertexAttribArray(0)

# ------------------------
# Projection Matrix
# ------------------------

projection = pyrr.matrix44.create_perspective_projection_matrix(
    60, 1.0, 0.1, 100
)

proj_loc = glGetUniformLocation(shader, "projection")
glUniformMatrix4fv(proj_loc, 1, GL_FALSE, projection)

# ------------------------
# Animation & Movement Variables
# ------------------------

angle = 0.0

cube_positions = [
    [0, 0, 0],
    [1.5, 0.5, -3.5],
    [-1.5, 0.5, -3.5]
]
  # [X, Y, Z position]

speed = 0.005

# ------------------------
# Render Loop
# ------------------------

while not glfw.window_should_close(window):

    glfw.poll_events()

    # -------- Keyboard Movement --------

    # if glfw.get_key(window, glfw.KEY_W) == glfw.PRESS:
    #     cube_pos[2] += speed   # Forward

    # if glfw.get_key(window, glfw.KEY_S) == glfw.PRESS:
    #     cube_pos[2] -= speed   # Backward

    # if glfw.get_key(window, glfw.KEY_A) == glfw.PRESS:
    #     cube_pos[0] -= speed   # Left

    # if glfw.get_key(window, glfw.KEY_D) == glfw.PRESS:
    #     cube_pos[0] += speed   # Right

    # -------- Render --------

    glClearColor(0.1, 0.1, 0.15, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    angle += 0.001

    angle_loc = glGetUniformLocation(shader, "angle")
    glUniform1f(angle_loc, angle)

    # For single Cube
 
    # offset_loc = glGetUniformLocation(shader, "offset")
    # glUniform3f(offset_loc, cube_pos[0], cube_pos[1], cube_pos[2])
    # glDrawArrays(GL_TRIANGLES, 0, 36)

    # For Multiple Cubes

    offset_loc = glGetUniformLocation(shader, "offset")
    color_loc = glGetUniformLocation(shader, "cubeColor")

    colors = [
        (1, 0, 0),   # Red
        (0, 1, 0),   # Green
        (0, 0, 1),   # Blue
        (1, 1, 0)    # Yellow
    ]

    for i, pos in enumerate(cube_positions):

        # Set cube position
        glUniform3f(offset_loc, pos[0], pos[1], pos[2])

        # Set cube color
        c = colors[i % len(colors)]
        glUniform3f(color_loc, c[0], c[1], c[2])

        # Draw cube
        glDrawArrays(GL_TRIANGLES, 0, 36)



    glfw.swap_buffers(window)

glfw.terminate()
