import glfw
from OpenGL.GL import *
from OpenGL.GL.shaders import compileProgram, compileShader
import numpy as np
import pyrr

# ------------------------
# Window Setup
# ------------------------

glfw.init()
window = glfw.create_window(1000, 1000, "3D World Building Demo", None, None)
glfw.make_context_current(window)

glEnable(GL_DEPTH_TEST)

# ------------------------
# Plane Geometry
# ------------------------

plane_vertices = np.array([

    -5, 0,  5,
     5, 0,  5,
     5, 0, -5,

    -5, 0,  5,
     5, 0, -5,
    -5, 0, -5

], dtype=np.float32)

# ------------------------
# Cube Geometry
# ------------------------

cube_vertices = np.array([

    -0.5,-0.5,-0.5,  0.5,-0.5,-0.5,  0.5, 0.5,-0.5,
     0.5, 0.5,-0.5, -0.5, 0.5,-0.5, -0.5,-0.5,-0.5,

    -0.5,-0.5, 0.5,  0.5,-0.5, 0.5,  0.5, 0.5, 0.5,
     0.5, 0.5, 0.5, -0.5, 0.5, 0.5, -0.5,-0.5, 0.5,

    -0.5, 0.5, 0.5, -0.5, 0.5,-0.5, -0.5,-0.5,-0.5,
    -0.5,-0.5,-0.5, -0.5,-0.5, 0.5, -0.5, 0.5, 0.5,

     0.5, 0.5, 0.5,  0.5, 0.5,-0.5,  0.5,-0.5,-0.5,
     0.5,-0.5,-0.5,  0.5,-0.5, 0.5,  0.5, 0.5, 0.5,

    -0.5,-0.5,-0.5,  0.5,-0.5,-0.5,  0.5,-0.5, 0.5,
     0.5,-0.5, 0.5, -0.5,-0.5, 0.5, -0.5,-0.5,-0.5,

    -0.5,0.5,-0.5,   0.5,0.5,-0.5,   0.5,0.5, 0.5,
     0.5,0.5, 0.5,  -0.5,0.5, 0.5,  -0.5,0.5,-0.5

], dtype=np.float32)

# ------------------------
# Shaders
# ------------------------

vertex_shader = open("basic.vert").read()
fragment_shader = open("basic.frag").read()

shader = compileProgram(
    compileShader(vertex_shader, GL_VERTEX_SHADER),
    compileShader(fragment_shader, GL_FRAGMENT_SHADER)
)

glUseProgram(shader)

# ------------------------
# Plane VAO
# ------------------------

planeVAO = glGenVertexArrays(1)
planeVBO = glGenBuffers(1)

glBindVertexArray(planeVAO)
glBindBuffer(GL_ARRAY_BUFFER, planeVBO)
glBufferData(GL_ARRAY_BUFFER, plane_vertices.nbytes, plane_vertices, GL_STATIC_DRAW)

glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 0, None)
glEnableVertexAttribArray(0)

# ------------------------
# Cube VAO
# ------------------------

cubeVAO = glGenVertexArrays(1)
cubeVBO = glGenBuffers(1)

glBindVertexArray(cubeVAO)
glBindBuffer(GL_ARRAY_BUFFER, cubeVBO)
glBufferData(GL_ARRAY_BUFFER, cube_vertices.nbytes, cube_vertices, GL_STATIC_DRAW)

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

offset_loc = glGetUniformLocation(shader, "offset")
color_loc = glGetUniformLocation(shader, "cubeColor")
angle_loc = glGetUniformLocation(shader, "angle")

camera_loc = glGetUniformLocation(shader, "cameraPos")     # <<< ADDED
camera_yaw_loc = glGetUniformLocation(shader, "cameraYaw") # <<< ADDED

# ------------------------
# Camera Setup
# ------------------------

camera_pos = np.array([0.0, 1.5, 6.0])
camera_speed = 0.08

camera_yaw = 0.0           # <<< ADDED
rotation_speed = 0.003      # <<< ADDED

# ------------------------
# World Building System
# ------------------------

cube_positions = []

footprint = [
    (-0.5, -0.5),
    ( 0.5, -0.5),
    (-0.5,  0.5),
    ( 0.5,  0.5)
]

spacing = 1.2

current_layer = 0
current_index = 0

max_layers = 10

spawn_interval = 0.5
last_spawn_time = 0

colors = [
    (1,0,0),
    (0,1,0),
    (0,0,1),
    (1,1,0)
]

angle = 0.0

# ------------------------
# Render Loop
# ------------------------

while not glfw.window_should_close(window):

    glfw.poll_events()

    glClearColor(0.1, 0.1, 0.15, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    angle += 0.001

    # ---------------- CAMERA DIRECTION ----------------

    forward_x = np.sin(camera_yaw)      # <<< ADDED
    forward_z = -np.cos(camera_yaw)     # <<< ADDED

    right_x = np.cos(camera_yaw)        # <<< ADDED
    right_z = np.sin(camera_yaw)        # <<< ADDED

    # ---------------- CAMERA ROTATION ----------------

    if glfw.get_key(window, glfw.KEY_LEFT_BRACKET) == glfw.PRESS:
        camera_yaw -= rotation_speed   # <<< ADDED

    if glfw.get_key(window, glfw.KEY_RIGHT_BRACKET) == glfw.PRESS:
        camera_yaw += rotation_speed   # <<< ADDED

    # ---------------- CAMERA MOVEMENT ----------------

    if glfw.get_key(window, glfw.KEY_W) == glfw.PRESS:
        camera_pos[0] += forward_x * camera_speed
        camera_pos[2] += forward_z * camera_speed

    if glfw.get_key(window, glfw.KEY_S) == glfw.PRESS:
        camera_pos[0] -= forward_x * camera_speed
        camera_pos[2] -= forward_z * camera_speed

    if glfw.get_key(window, glfw.KEY_A) == glfw.PRESS:
        camera_pos[0] -= right_x * camera_speed
        camera_pos[2] += right_z * camera_speed

    if glfw.get_key(window, glfw.KEY_D) == glfw.PRESS:
        camera_pos[0] += right_x * camera_speed
        camera_pos[2] -= right_z * camera_speed

    if glfw.get_key(window, glfw.KEY_Q) == glfw.PRESS:
        camera_pos[1] -= camera_speed

    if glfw.get_key(window, glfw.KEY_E) == glfw.PRESS:
        camera_pos[1] += camera_speed

    # Send camera data to shader
    glUniform3f(camera_loc, camera_pos[0], camera_pos[1], camera_pos[2])   # <<< ADDED
    glUniform1f(camera_yaw_loc, camera_yaw)                                # <<< ADDED

    # ---------------- BUILDING TIMER ----------------

    current_time = glfw.get_time()

    if current_time - last_spawn_time > spawn_interval:

        if current_layer < max_layers:

            fx, fz = footprint[current_index]

            x = fx * spacing
            z = fz * spacing

            y = 0.5 + current_layer * 1.0

            cube_positions.append([x, y, z])

            current_index += 1

            if current_index >= len(footprint):
                current_index = 0
                current_layer += 1

            last_spawn_time = current_time

    # ---------------- DRAW PLANE ----------------

    glBindVertexArray(planeVAO)

    glUniform1f(angle_loc, 0.0)
    glUniform3f(offset_loc, 0, -1, 0)
    glUniform3f(color_loc, 0.6, 0.6, 0.6)

    glDrawArrays(GL_TRIANGLES, 0, 6)

    # ---------------- DRAW CUBES ----------------

    glBindVertexArray(cubeVAO)

    for i, pos in enumerate(cube_positions):

        glUniform1f(angle_loc, angle)
        glUniform3f(offset_loc, pos[0], pos[1], pos[2])

        c = colors[i % len(colors)]
        glUniform3f(color_loc, *c)

        glDrawArrays(GL_TRIANGLES, 0, 36)

    glfw.swap_buffers(window)

glfw.terminate()
