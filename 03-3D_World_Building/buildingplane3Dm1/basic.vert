#version 330 core

layout (location = 0) in vec3 position;

uniform mat4 projection;
uniform vec3 offset;
uniform float angle;
uniform vec3 cameraPos;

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

    vec4 pos = rotateY * vec4(position, 1.0);

    // Model transform (object position)
    pos.xyz += offset;

    // View transform (camera movement)
    pos.xyz -= cameraPos;

    gl_Position = projection * pos;
}
