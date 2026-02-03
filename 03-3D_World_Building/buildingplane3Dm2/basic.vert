#version 330 core

layout (location = 0) in vec3 position;

uniform mat4 projection;
uniform vec3 offset;
uniform float angle;
uniform vec3 cameraPos;

uniform float cameraYaw;   // <<< ADDED (camera rotation angle)

void main()
{
    float c = cos(angle);
    float s = sin(angle);

    // Cube rotation (MODEL rotation)
    mat4 rotateY = mat4(
         c, 0, s, 0,
         0, 1, 0, 0,
        -s, 0, c, 0,
         0, 0, 0, 1
    );

    vec4 pos = rotateY * vec4(position, 1.0);

    // Move object to world position
    pos.xyz += offset;

    // ---------------- CAMERA TRANSFORM ----------------

    // Move world opposite to camera
    pos.xyz -= cameraPos;

    // Camera yaw rotation (VIEW rotation)
    float cy = cos(-cameraYaw);
    float sy = sin(-cameraYaw);

    mat4 viewRotate = mat4(
         cy, 0, sy, 0,
          0, 1,  0, 0,
        -sy, 0, cy, 0,
          0, 0,  0, 1
    );

    pos = viewRotate * pos;

    // Projection
    gl_Position = projection * pos;
}
