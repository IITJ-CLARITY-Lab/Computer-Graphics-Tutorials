import numpy as np

def CreateHexagon(center, radius, colour, n = 6):
    vertices = [center[0], center[1], center[2], colour[0], colour[1], colour[2]]
    indices = []

    angle=2 * np.pi / n
    for i in range(n):
        vertices += [
            center[0] + radius * np.cos(float(i *angle)),
            center[1] + radius * np.sin(float(i * angle)),
            center[2],
            colour[0],
            colour[1],
            colour[2],
            ]
        
        ind1 = i+1
        ind2 = i+2 if i != n-1 else 1
        indices += [0, ind1, ind2]

    return (vertices, indices)    

obj1Verts, obj1Inds = CreateHexagon([0,0,0],5, [1,0,0], 6)
obj1Props = {
    'vertices' : np.array(obj1Verts, dtype = np.float32),
    
    'indices' : np.array(obj1Inds, dtype = np.uint32),

    'position' : np.array([0, 0, 0], dtype = np.float32),

    'rotation_z' : 0.0,

    'scale' : np.array([15, 15, 1], dtype = np.float32),

    'dis' : 125,

    'velocity' : np.array([0, 0, 0], dtype = np.float32)
}