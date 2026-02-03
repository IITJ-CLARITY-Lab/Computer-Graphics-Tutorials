#version 330 core

layout (location = 0) in vec3 position;


uniform float angle;
uniform mat4 projection;
uniform vec3 offset;   // Cube position

void main()
{
    float c = cos(angle);
    float s = sin(angle);

    // Rotate cube
    mat4 rotateY = mat4(
         c, 0, s, 0,
         0, 1, 0, 0,
        -s, 0, c, 0,
         0, 0, 0, 1
    );

    vec4 pos = rotateY * vec4(position, 1.0);

    // Move cube (MODEL TRANSLATION)
    pos.xyz += offset;

    // Push cube away from camera
    pos.z -= 3.0;

    gl_Position = projection * pos;
}
