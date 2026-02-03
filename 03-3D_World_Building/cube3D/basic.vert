#version 330 core

layout (location = 0) in vec3 position;

uniform float angle;
uniform mat4 projection;

void main()
{
    float c = cos(angle);
    float s = sin(angle);

    // Rotate cube around Y axis
    mat4 rotateY = mat4(
         c, 0, s, 0,
         0, 1, 0, 0,
        -s, 0, c, 0,
         0, 0, 0, 1
    );

    // Push cube away from camera (Z = -3)
    vec4 pos = rotateY * vec4(position, 1.0);
    pos.z -= 3.0;

    gl_Position = projection * pos;
}
