#version 330 core

layout (location = 0) in vec3 position;

uniform float angle;

void main()
{
    float c = cos(angle);
    float s = sin(angle);

    // Rotate around Y axis
    mat3 rotateY = mat3(
         c, 0, s,
         0, 1, 0,
        -s, 0, c
    );

    vec3 rotatedPos = rotateY * position;

    gl_Position = vec4(rotatedPos, 1.0);
}
