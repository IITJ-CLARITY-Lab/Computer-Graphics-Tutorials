#version 330 core

layout (location = 0) in vec3 position;

uniform mat4 projection;
uniform vec3 offset;
uniform float angle;

void main()
{
    float c = cos(angle);
    float s = sin(angle);

    // Rotation around Y axis
    mat4 rotateY = mat4(
         c, 0, s, 0,
         0, 1, 0, 0,
        -s, 0, c, 0,
         0, 0, 0, 1
    );

    vec4 pos = rotateY * vec4(position, 1.0);

    // Move object
    pos.xyz += offset;

    // Push scene into view
    pos.z -= 6.0;

    gl_Position = projection * pos;
}
