
import math

import moderngl
import moderngl_window as mglw
import numpy as np

from engines.base_engine import BaseEngine


QUAD_VERTEX = """
#version 330

in vec2 in_position;

void main() {
    gl_Position = vec4(in_position, 0.0, 1.0);
}
"""


BACKGROUND = """
#version 330

uniform vec2 resolution;
uniform vec3 palette[4];
uniform float amplitude;

out vec4 fragColor;

void main() {
    vec2 p = (
        gl_FragCoord.xy - resolution * 0.5
    ) / resolution.y;

    p.y -= 0.045;

    float glow = exp(-dot(p, p) * 9.0);

    vec3 colour = vec3(0.008, 0.005, 0.012);

    colour += palette[0] * glow * 0.28;

    colour += palette[1] * glow
        * (0.06 + amplitude * 0.09);

    colour += palette[2]
        * exp(-dot(p, p) * 28.0) * 0.035;

    colour += palette[3] * glow * 0.004;

    fragColor = vec4(colour, 1.0);
}
"""


PARTICLE_VERTEX = """
#version 330

in vec3 in_position;
in vec3 in_random;

uniform vec2 resolution;

uniform float time;
uniform float amplitude;
uniform float bass;
uniform float mid;
uniform float treble;
uniform float onset;
uniform float burst;

out float brightness;
out float shade;

void main() {
    vec3 p = in_position;

    float a = time * 0.16;

    p.xz = mat2(
        cos(a), -sin(a),
        sin(a), cos(a)
    ) * p.xz;

    float phase = in_random.x * 6.28318;

    p += 0.035 * sin(
        p.yzx * 5.0 + time * 0.7 + phase
    );

    p.x += mid * 0.10 * sin(
        p.y * 4.0 + time
    );

    p.y += mid * 0.07 * sin(
        p.z * 4.0 - time
    );

    p += treble * 0.018 * sin(
        time * 12.0 + phase + p.zxy * 9.0
    );

    float radius =
        0.19
        + amplitude * 0.105
        + bass * 0.045
        + onset * 0.025;

    float spread = sin(
        3.14159265 * clamp(
            burst / 2.2, 0.0, 1.0
        )
    );

    p *= radius + spread * (
        0.06 + in_random.y * 0.22
    );

    float perspective = 1.0 / (
        1.0 - p.z * 0.65
    );

    vec2 pos = p.xy * perspective;

    pos.y += 0.045;

    gl_Position = vec4(
        pos * 2.0 * vec2(
            resolution.y / resolution.x,
            1.0
        ),
        0.0,
        1.0
    );

    gl_PointSize = (
        2.8 + in_random.z * 5.5
    ) * perspective * clamp(
        resolution.y / 720.0,
        0.7,
        2.0
    );

    brightness = (
        0.22 + in_random.z * 0.55
    ) * clamp(
        0.8 + p.z,
        0.4,
        1.2
    );

    shade = in_random.y;
}
"""


PARTICLE_FRAGMENT = """
#version 330

uniform vec3 palette[4];

in float brightness;
in float shade;

out vec4 fragColor;

void main() {
    float r = length(
        gl_PointCoord - 0.5
    ) * 2.0;

    float core = exp(-r * r * 15.0);

    float halo = exp(-r * r * 4.0)
        * (1.0 - smoothstep(0.65, 1.0, r));

    vec3 colour = mix(
        palette[2],
        palette[3],
        shade
    );

    fragColor = vec4(
        colour
        * (core + halo * 0.23)
        * brightness,
        1.0
    );
}
"""


BUTTON_FRAGMENT = """
#version 330

uniform vec2 resolution;
uniform vec3 palette[4];
uniform sampler2D label_texture;

out vec4 fragColor;

void main() {
    vec2 p = gl_FragCoord.xy - vec2(
        resolution.x * 0.5,
        resolution.y * 0.075
    );

    vec2 half_size = vec2(
        min(180.0, resolution.x * 0.46),
        21.0
    );

    vec2 q = abs(p) - half_size + 12.0;

    float d = length(max(q, 0.0))
        + min(max(q.x, q.y), 0.0)
        - 12.0;

    if (d > 1.0) {
        discard;
    }

    float edge = 1.0 - smoothstep(
        0.0, 1.5, abs(d)
    );

    vec2 uv = p / (half_size * 2.0) + 0.5;

    float label = texture(
        label_texture, uv
    ).r;

    vec3 colour = mix(
        vec3(0.025, 0.018, 0.03),
        palette[1],
        0.13
    );

    colour = mix(
        colour,
        palette[2],
        edge * 0.65
    );

    colour = mix(
        colour,
        mix(palette[3], vec3(1.0), 0.45),
        label
    );

    fragColor = vec4(colour, 1.0);
}
"""


GLYPHS = {
    "A": [
        "01110", "10001", "10001",
        "11111", "10001", "10001", "10001"
    ],
    "C": [
        "01111", "10000", "10000",
        "10000", "10000", "10000", "01111"
    ],
    "E": [
        "11111", "10000", "10000",
        "11110", "10000", "10000", "11111"
    ],
    "G": [
        "01110", "10001", "10000",
        "10111", "10001", "10001", "01110"
    ],
    "H": [
        "10001", "10001", "10001",
        "11111", "10001", "10001", "10001"
    ],
    "L": [
        "10000", "10000", "10000",
        "10000", "10000", "10000", "11111"
    ],
    "N": [
        "10001", "11001", "10101",
        "10011", "10001", "10001", "10001"
    ],
    "O": [
        "01110", "10001", "10001",
        "10001", "10001", "10001", "01110"
    ],
    "P": [
        "11110", "10001", "10001",
        "11110", "10000", "10000", "10000"
    ],
    "R": [
        "11110", "10001", "10001",
        "11110", "10100", "10010", "10001"
    ],
    "S": [
        "01111", "10000", "10000",
        "01110", "00001", "00001", "11110"
    ],
    "T": [
        "11111", "00100", "00100",
        "00100", "00100", "00100", "00100"
    ],
    "U": [
        "10001", "10001", "10001",
        "10001", "10001", "10001", "01110"
    ],
}


def make_label():
    text = "PRESS SPACE TO CHANGE COLOUR"

    pixels = np.zeros(
        (42, 360),
        dtype=np.uint8
    )

    scale = 2

    x = (
        360 - (len(text) * 6 - 1) * scale
    ) // 2

    for char in text:
        for row, line in enumerate(
            GLYPHS.get(char, [])
        ):
            for col, value in enumerate(line):
                if value == "1":
                    pixels[
                        14 + row * scale:
                        14 + (row + 1) * scale,

                        x + col * scale:
                        x + (col + 1) * scale
                    ] = 255

        x += 6 * scale

    return np.flipud(pixels).copy()


class ModernGLEngine(BaseEngine):

    PALETTES = [
        [
            (100, 20, 61),
            (169, 30, 98),
            (233, 79, 155),
            (255, 181, 213),
        ],
        [
            (16, 45, 89),
            (24, 95, 168),
            (72, 165, 232),
            (168, 221, 255),
        ],
        [
            (118, 44, 25),
            (198, 83, 32),
            (242, 139, 48),
            (255, 209, 138),
        ],
        [
            (57, 32, 94),
            (112, 68, 163),
            (177, 122, 224),
            (228, 201, 255),
        ],
        [
            (75, 7, 30),
            (148, 19, 51),
            (213, 45, 80),
            (255, 130, 152),
        ],
        [
            (7, 60, 72),
            (8, 126, 139),
            (54, 197, 201),
            (176, 243, 239),
        ],
    ]

    def __init__(
        self,
        width: int,
        height: int,
        title: str,
        target_fps: int = 60,
    ) -> None:

        super().__init__(
            width,
            height,
            title,
            target_fps,
        )

        self.palette_index = 0

        self.palette_data = np.asarray(
            self.PALETTES,
            dtype=np.float32,
        ) / 255.0

        self.current_palette = (
            self.palette_data[0].copy()
        )

        self.animation_time = 0.0

        self.bass_level = 0.0
        self.mid_level = 0.0
        self.treble_level = 0.0
        self.onset_level = 0.0
        self.amplitude_level = 0.0

        self.feature_scales = {
            "bass": 1.0,
            "mid": 1.0,
            "treble": 1.0,
            "onset": 1.0,
            "amplitude": 0.05,
        }

        self._should_close = False

    def setup(self) -> None:

        mglw.settings.WINDOW.update({
            "class": (
                "moderngl_window.context.pyglet.Window"
            ),
            "size": (
                self.width,
                self.height,
            ),
            "title": self.title,
            "resizable": True,
            "fullscreen": False,
        })

        self.window = (
            mglw.create_window_from_settings()
        )

        self.ctx = self.window.ctx

        self.window.key_event_func = (
            self._on_key_event
        )

        self.window.mouse_press_event_func = (
            self._on_mouse_press
        )

        self.burst_time = 2.2

        self.background = self.ctx.program(
            vertex_shader=QUAD_VERTEX,
            fragment_shader=BACKGROUND,
        )

        self.particles = self.ctx.program(
            vertex_shader=PARTICLE_VERTEX,
            fragment_shader=PARTICLE_FRAGMENT,
        )

        self.button = self.ctx.program(
            vertex_shader=QUAD_VERTEX,
            fragment_shader=BUTTON_FRAGMENT,
        )

        quad = np.array(
            [
                -1, -1,
                 1, -1,
                -1,  1,
                 1,  1,
            ],
            dtype="f4",
        )

        self.vbo = self.ctx.buffer(
            quad.tobytes()
        )

        self.background_vao = (
            self.ctx.vertex_array(
                self.background,
                [
                    (
                        self.vbo,
                        "2f",
                        "in_position",
                    )
                ],
            )
        )

        self.button_vao = (
            self.ctx.vertex_array(
                self.button,
                [
                    (
                        self.vbo,
                        "2f",
                        "in_position",
                    )
                ],
            )
        )

        rng = np.random.default_rng(42)

        points = rng.normal(
            size=(1500, 3)
        )

        points /= np.linalg.norm(
            points,
            axis=1,
            keepdims=True,
        )

        points *= (
            rng.random((1500, 1)) ** 0.23
        )

        data = np.column_stack(
            (
                points,
                rng.random((1500, 3)),
            )
        ).astype("f4")

        self.particle_vbo = self.ctx.buffer(
            data.tobytes()
        )

        self.particle_vao = (
            self.ctx.vertex_array(
                self.particles,
                [
                    (
                        self.particle_vbo,
                        "3f 3f",
                        "in_position",
                        "in_random",
                    )
                ],
            )
        )

        self.label = self.ctx.texture(
            (360, 42),
            1,
            make_label().tobytes(),
        )

        self.label.filter = (
            moderngl.LINEAR,
            moderngl.LINEAR,
        )

        self.button[
            "label_texture"
        ].value = 0

        self.update_uniforms()

    def change_colour(self):

        self.palette_index = (
            self.palette_index + 1
        ) % len(self.PALETTES)

        self.burst_time = 0.0

    def _on_key_event(
        self,
        key,
        action,
        modifiers,
    ):

        if action != self.window.keys.ACTION_PRESS:
            return

        if key == self.window.keys.ESCAPE:
            self._should_close = True

        elif key == self.window.keys.SPACE:
            self.change_colour()

    def _on_mouse_press(
        self,
        x,
        y,
        button,
    ):

        w, h = self.window.size

        if (
            button == 1
            and abs(x - w / 2) <= min(
                180, w * 0.46
            )
            and abs(y - h * 0.925) <= 21
        ):
            self.change_colour()

    def handle_events(self) -> bool:

        return not (
            self.window.is_closing
            or self._should_close
        )

    def update(
        self,
        audio_features: dict,
        delta_time: float,
    ) -> None:

        delta_time = min(
            max(delta_time, 0.0),
            0.1,
        )

        self.animation_time += delta_time

        self.burst_time = min(
            2.2,
            self.burst_time + delta_time,
        )

        colour_fraction = (
            1.0 - math.exp(-3.5 * delta_time)
        )

        self.current_palette += (
            self.palette_data[self.palette_index]
            - self.current_palette
        ) * colour_fraction

        def normalise_feature(
            name: str
        ) -> float:

            value = float(
                audio_features.get(name, 0.0)
            )

            if not math.isfinite(value):
                return 0.0

            value = max(0.0, value)

            scale = self.feature_scales[name]

            if value > scale:
                scale = value

            else:
                scale *= math.exp(
                    -0.15 * delta_time
                )

            scale = max(scale, 0.000001)

            self.feature_scales[name] = scale

            return min(1.0, value / scale)

        targets = {
            "bass": normalise_feature("bass"),
            "mid": normalise_feature("mid"),
            "treble": normalise_feature("treble"),
            "onset": normalise_feature("onset"),
            "amplitude": normalise_feature(
                "amplitude"
            ),
        }

        def smooth(
            current: float,
            target: float,
        ) -> float:

            rate = (
                14.0 if target > current else 5.0
            )

            fraction = (
                1.0 - math.exp(
                    -rate * delta_time
                )
            )

            return current + (
                target - current
            ) * fraction

        self.bass_level = smooth(
            self.bass_level,
            targets["bass"],
        )

        self.mid_level = smooth(
            self.mid_level,
            targets["mid"],
        )

        self.treble_level = smooth(
            self.treble_level,
            targets["treble"],
        )

        self.onset_level = smooth(
            self.onset_level,
            targets["onset"],
        )

        self.amplitude_level = smooth(
            self.amplitude_level,
            targets["amplitude"],
        )

        self.update_uniforms()

    def update_uniforms(self):

        w, h = self.window.buffer_size

        for program in (
            self.background,
            self.particles,
            self.button,
        ):

            program["resolution"].value = (
                float(w),
                float(h),
            )

            program["palette"].write(
                self.current_palette.astype(
                    "f4"
                ).tobytes()
            )

        self.background["amplitude"].value = (
            self.amplitude_level
        )

        for name in (
            "bass",
            "mid",
            "treble",
            "onset",
            "amplitude",
        ):

            self.particles[name].value = getattr(
                self,
                name + "_level",
            )

        self.particles["time"].value = (
            self.animation_time
        )

        self.particles["burst"].value = (
            self.burst_time
        )

    def render(self):

        w, h = self.window.buffer_size

        self.ctx.viewport = (
            0, 0, w, h
        )

        self.ctx.disable(
            moderngl.BLEND
        )

        self.background_vao.render(
            mode=moderngl.TRIANGLE_STRIP
        )

        self.ctx.enable(
            moderngl.BLEND
            | moderngl.PROGRAM_POINT_SIZE
        )

        self.ctx.blend_func = (
            moderngl.ONE,
            moderngl.ONE,
        )

        self.particle_vao.render(
            mode=moderngl.POINTS
        )

        self.ctx.disable(
            moderngl.BLEND
        )

        self.label.use(location=0)

        self.button_vao.render(
            mode=moderngl.TRIANGLE_STRIP
        )

        self.window.swap_buffers()

    def teardown(self):

        for resource in (
            self.background_vao,
            self.particle_vao,
            self.button_vao,
            self.vbo,
            self.particle_vbo,
            self.label,
            self.background,
            self.particles,
            self.button,
        ):
            resource.release()

        self.window.close()
