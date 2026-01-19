# Python OpenGL Tutorial

## Steps to Get Started: 
### 1. Install Required libraries (Recommended python 3.9):
```sh
conda create -n pyopengl_tutorial python=3.9 -y
conda activate pyopengl_tutorial
pip install PyOpenGL PyOpenGL_accelerate pyrr glfw
```

### 2. Clone this Repository:
```sh
git clone --branch pyopengl --single-branch https://github.com/IITJ-CLARITY-Lab/Computer-Graphics-Tutorials.git
```

### 3. Steps to run 
Folder structure: 
```
02-2D_World_Building/
├── demo_0/
├── demo_1/
├── demo_2/
├── demo_3/
├── demo_4/
├── demo_5/
├── readme_resources/
└── readme.md
```
Navigate to respective demo folder and run the main python file in it.
example:


description: Simple GLFW window on the screen
```sh
cd demo_0/
python 0_simple_window.py
```
decription: Simple Triangle on the screen
```sh
cd demo_1/
python 1_geometry.py
```

decription: Simple Triangle on the screen
```sh
cd demo_2/
python 1_shaders.py
```

decription: Simple Triangle on the screen
```sh

cd demo_3/
python 2_shaders.py
```
description: Creating a circle, and navigating with A,S,W,D keyboard keys
```sh

cd demo_3/
python 3_objects.py
```
description: Circle spawning from center when <space-bar> input, and settling at bottom because of gravity
```sh

cd demo_4/
python 4_objects.py
```
![loading animation](readme_resources/exercise_2_soln.gif)



description: Oscillating and rolling hexagon
```sh
cd demo_5/
python 5_objects.py
```
![loading animation](readme_resources/exercise_1_soln.gif)


## References
Use the following reference links to further learn python opengl
1. [Youtube tutorial series](https://www.youtube.com/playlist?list=PL1P11yPQAo7opIg8r-4BMfh1Z_dCOfI0y)
2. [Opengl tutorial website (For theory part)](https://learnopengl.com/)
3. [Opengl documentation](https://docs.gl/)