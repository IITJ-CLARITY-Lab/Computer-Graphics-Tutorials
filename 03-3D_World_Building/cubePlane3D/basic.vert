#version 330 core

layout (location = 0) in vec3 position;

uniform mat4 projection;
uniform vec3 offset;

void main()
{
    vec4 pos = vec4(position, 1.0);

    // Move object
    pos.xyz += offset;

    // Push scene into screen
    pos.z -= 6.0;

    gl_Position = projection * pos;
}
