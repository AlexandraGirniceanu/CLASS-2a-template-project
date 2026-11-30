
# CLASS-2a | Interactive Audio Visualisation

## 1. Project Overview

This project is a real-time, interactive audio visualisation developed for the CLASS-2a Models, Methods and Practice in Computer Science unit at Norwich University of the Arts.

The application transforms audio data into a three-dimensional particle sphere that responds to changes in music. The visualisation consists of 1,500 glowing particles, smooth colour transitions and a soft background glow.

The project is designed for an interactive exhibition, allowing visitors to explore the relationship between sound, movement and colour.

The application was developed by extending the original CLASS-2a template provided by the university.

## 2. Main Features

- Real-time audio analysis.
- 1,500 GPU-rendered particles.
- Three-dimensional particle movement.
- Audio-reactive expansion and contraction.
- Six interchangeable colour palettes.
- Smooth colour transitions.
- Interactive particle bursts.
- On-screen visitor instructions.
- Mouse and keyboard interaction.
- Synchronised audio playback.
- Continuous music looping.
- Delta-time-based animation.
- Real-time FPS monitoring.

## 3. Installation and Setup

### Requirements

- Python compatible with the project's pyproject.toml.
- uv package and environment manager.
- A graphics device supporting OpenGL 3.3.
- Keyboard or mouse.
- Speakers or headphones.

All required Python dependencies are included in pyproject.toml and uv.lock.

### Running the Application

Open the project folder in Visual Studio Code.

Open the integrated terminal and run:

```bash
uv sync
```

This creates the virtual environment and installs the required dependencies.

To launch the application, run:

```bash
uv run python main.py
```

The music and visualisation will start automatically.

## 4. Visitor Controls

| Control | Action |
| --- | --- |
| Space | Change colour palette and release particles |
| Click the on-screen button | Change colour palette and release particles |
| Escape | Close the application |

The application includes an on-screen button to help visitors understand how to interact without requiring separate instructions.

When the visitor changes the colour, the particles expand outwards before gradually returning to the sphere.

## 5. Audio Source

Audio track: Wonders of the Earth

Audio file: grand_project-wonders-of-the-earth-550792.mp3

Sample rate: 22,050 Hz

Duration: Approximately 149.60 seconds

Analysis window size: 1,024 samples

The audio is loaded using librosa and analysed using NumPy. The application extracts audio features in real time using the current playback position.

The track automatically restarts near the end to support continuous exhibition use.

## 6. Audio Feature Mapping

| Audio Feature | Visual Response |
| --- | --- |
| RMS amplitude | Overall particle sphere size |
| Bass frequencies | Outward expansion |
| Mid frequencies | Organic shape deformation |
| Treble frequencies | Small particle vibrations |
| Onset detection | Short outward pulses |

The audio features are normalised and smoothed before being passed to the rendering engine. This reduces sudden changes and creates more natural movement.

Frequency analysis is performed using the Fast Fourier Transform (FFT).

The frequency ranges are divided into:

- Bass: Below 250 Hz.
- Mid: 250 Hz to below 2,000 Hz.
- Treble: 2,000 Hz and above.

The audio pipeline also extracts peak amplitude, spectral centroid and 160 frequency bands as part of the technical development.

## 7. Visual Design

The original visualisation used a glowing wireframe mesh that changed shape in response to music.

During development, I decided to simplify the design by replacing the mesh with a particle-based sphere. This created a softer and more organic appearance while retaining the relationship between sound and movement.

The final design uses six colour palettes:

- Pink
- Blue
- Orange
- Purple
- Red
- Teal

Pink is the default colour palette.

The particle burst provides immediate visual feedback when visitors interact with the application.

## 8. Technologies Used

| Technology | Purpose |
| --- | --- |
| Python | Main programming language |
| NumPy | Numerical processing and FFT analysis |
| librosa | Audio loading and analysis |
| ModernGL | GPU-based rendering |
| ModernGL Window | Window and graphics context management |
| Pyglet | Audio playback and window integration |
| GLSL | Particle and background shaders |
| uv | Dependency and environment management |
| Git and GitHub | Version control |
| Visual Studio Code | Development environment |

## 9. Project Structure

```text
CLASS-2a-template-project/
│
├── audio/
│   ├── pipeline.py
│   ├── track.wav
│   └── grand_project-wonders-of-the-earth-550792.mp3
│
├── engines/
│   ├── base_engine.py
│   ├── modern_gl_engine.py
│   ├── pygame_engine.py
│   └── pyglet_engine.py
│
├── main.py
├── scratch_spectrum.py
├── test_amplitude.py
├── pyproject.toml
├── uv.lock
├── LICENSE
└── README.md
```

### main.py

Manages audio playback, synchronisation, application configuration and music looping.

### audio/pipeline.py

Loads the audio file and extracts amplitude, frequency and onset features.

### engines/base_engine.py

Manages the main application loop, delta time and FPS measurements.

### engines/modern_gl_engine.py

Manages the particle system, shaders, colour palettes, background lighting and visitor interaction.

The other rendering engines and testing scripts have been retained as part of the original template and development process.

## 10. Performance

The application targets 60 frames per second.

During development, an earlier Pyglet visualisation achieved approximately 2 to 4 FPS on my laptop. I changed to ModernGL to improve rendering performance.

The final particle visualisation generally achieved approximately 58 FPS during testing, with occasional lower readings.

The particle positions and visual effects are calculated using GPU shaders. Delta time is used to maintain consistent animation speed when the frame rate changes.

## 11. Testing

The final application was tested for:

- Successful application startup.
- Audio playback and synchronisation.
- Audio-reactive particle movement.
- Keyboard interaction.
- Mouse interaction.
- Colour transitions.
- Particle burst animation.
- Continuous music looping.
- Rendering performance.
- Application shutdown.

The application was tested on a Windows computer with integrated graphics.

Windowed mode is supported. Full-screen compatibility may depend on the installed versions of Pyglet and ModernGL Window.

## 12. Development Process

The project was developed through the CLASS-2a technical workshops, covering:

1. Development environment setup.
2. Audio loading and amplitude extraction.
3. Frequency analysis and onset detection.
4. Real-time rendering and delta time.
5. Audio-to-visual mapping.
6. Visual design development.
7. Visitor interaction and performance testing.

GitHub was used throughout development to record changes and maintain a history of the project.

The original wireframe design was preserved before developing the final particle visualisation on a separate branch.

## 13. Supporting Documentation

Additional project evidence is provided separately:

- Technical Workshop Tasks.
- Supporting Documentation.
- Reflective Learning Summary.

These documents explain the development process, technical decisions, testing, design rationale and personal learning.

## 14. Acknowledgements

This project was developed using the original CLASS-2a template provided by Norwich University of the Arts.

Technical development was supported by the university workshops and the documentation for the following libraries:

- Python: https://docs.python.org/
- NumPy: https://numpy.org/doc/
- librosa: https://librosa.org/doc/
- ModernGL: https://moderngl.readthedocs.io/
- Pyglet: https://pyglet.readthedocs.io/
- uv: https://docs.astral.sh/uv/

## 15. Audio Attribution

Track: Wonders of the Earth

Artist: Grand Project

Audio source and licence details to be confirmed before final submission.

## 16. Academic Context

University: Norwich University of the Arts

Course: BSc (Hons) Computer Science

Unit: CLASS-2a Models, Methods and Practice in Computer Science

Academic Year: 2026/2027
