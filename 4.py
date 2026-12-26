import math
import random

import arcade

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_TITLE = "Для тебя ❤"

PINK = (255, 120, 160)
LIGHT_PINK = (255, 190, 220)
CREAM = (255, 245, 230)
GOLD = (255, 215, 120)
LAVENDER = (200, 160, 255)


class Heart:
    def __init__(self):
        self.reset()
        self.y = random.uniform(0, SCREEN_HEIGHT)

    def reset(self):
        self.x = random.uniform(0, SCREEN_WIDTH)
        self.y = -20
        self.size = random.uniform(8, 18)
        self.speed = random.uniform(40, 110)
        self.drift = random.uniform(-25, 25)
        self.phase = random.uniform(0, math.tau)
        self.color = random.choice([PINK, LIGHT_PINK, (255, 90, 130), (255, 160, 200)])
        self.alpha = random.randint(120, 255)

    def update(self, dt):
        self.y += self.speed * dt
        self.phase += dt * 2
        self.x += (self.drift + math.sin(self.phase) * 20) * dt
        if self.y > SCREEN_HEIGHT + 20:
            self.reset()
        if self.x < -20:
            self.x = SCREEN_WIDTH + 20
        elif self.x > SCREEN_WIDTH + 20:
            self.x = -20

    def draw(self):
        s = self.size
        c = (*self.color, self.alpha)
        arcade.draw_circle_filled(self.x - s * 0.5, self.y + s * 0.3, s * 0.6, c)
        arcade.draw_circle_filled(self.x + s * 0.5, self.y + s * 0.3, s * 0.6, c)
        arcade.draw_polygon_filled([
            (self.x - s * 1.05, self.y + s * 0.1),
            (self.x + s * 1.05, self.y + s * 0.1),
            (self.x, self.y - s * 1.1),
        ], c)


class Petal:
    def __init__(self):
        self.reset()
        self.y = random.uniform(0, SCREEN_HEIGHT)

    def reset(self):
        self.x = random.uniform(0, SCREEN_WIDTH)
        self.y = SCREEN_HEIGHT + 20
        self.size = random.uniform(3, 7)
        self.speed = random.uniform(30, 80)
        self.drift = random.uniform(-15, 15)
        self.phase = random.uniform(0, math.tau)
        self.angle = random.uniform(0, math.tau)
        self.spin = random.uniform(-2, 2)
        self.color = random.choice([
            (255, 200, 220), (255, 230, 240), (255, 180, 210),
            (255, 215, 180), (255, 240, 230)
        ])
        self.alpha = random.randint(130, 230)

    def update(self, dt):
        self.y -= self.speed * dt
        self.phase += dt * 2
        self.angle += self.spin * dt
        self.x += (self.drift + math.sin(self.phase) * 25) * dt
        if self.y < -20:
            self.reset()
        if self.x < -20:
            self.x = SCREEN_WIDTH + 20
        elif self.x > SCREEN_WIDTH + 20:
            self.x = -20

    def draw(self):
        c = (*self.color, self.alpha)
        arcade.draw_ellipse_filled(self.x, self.y, self.size * 2, self.size, c, self.angle)


class Sparkle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.t = random.uniform(0, math.tau)
        self.speed = random.uniform(2, 5)
        self.size = random.uniform(2, 5)
        self.color = random.choice([GOLD, CREAM, PINK, (255, 255, 255)])

    def update(self, dt):
        self.t += self.speed * dt

    def draw(self):
        p = 0.5 + 0.5 * math.sin(self.t)
        r = self.size * (0.5 + 0.7 * p)
        arcade.draw_circle_filled(self.x, self.y, r, (*self.color, int(120 + 120 * p)))
        arcade.draw_line(self.x - r * 2, self.y, self.x + r * 2, self.y, (*self.color, int(80 * p)), 1)
        arcade.draw_line(self.x, self.y - r * 2, self.x, self.y + r * 2, (*self.color, int(80 * p)), 1)


class CuteCat:
    """Милый котёнок с морганием, ушками и хвостиком."""
    def __init__(self, x, y, scale=1.0):
        self.x = x
        self.y = y
        self.scale = scale
        self.t = 0.0
        self.blink_t = 0.0
        self.blink = 1.0
        self.happy = 0.0

    def update(self, dt):
        self.t += dt
        if self.happy > 0:
            self.happy = max(0.0, self.happy - dt * 1.5)
        self.blink_t += dt
        if self.blink_t > 3.5:
            self.blink_t = 0
            self.blink = 0.1
        else:
            self.blink = min(1.0, self.blink + dt * 8)

    def draw(self):
        s = self.scale
        t = self.t
        breathe = 1.0 + 0.02 * math.sin(t * 2.2)
        s *= breathe
        x = self.x
        y = self.y + math.sin(t * 1.8) * 4
        bob = math.sin(t * 2) * 2

        arcade.draw_ellipse_filled(x, self.y - 12, 130 * s, 22 * s, (0, 0, 0, 50))

        tail_wave = math.sin(t * 4) * 22
        arcade.draw_line(x + 40 * s, y + 10 * s,
                         x + 90 * s, y + 40 * s + tail_wave,
                         (255, 180, 120), max(2, int(14 * s)))
        arcade.draw_circle_filled(x + 90 * s, y + 40 * s + tail_wave, 12 * s, (255, 220, 190))

        arcade.draw_ellipse_filled(x, y + 28 * s, 78 * s, 68 * s, (255, 180, 120))
        arcade.draw_ellipse_filled(x, y + 22 * s, 48 * s, 42 * s, (255, 230, 210))
        arcade.draw_ellipse_filled(x - 22 * s, y + 4 * s, 26 * s, 14 * s, (255, 210, 180))
        arcade.draw_ellipse_filled(x + 22 * s, y + 4 * s, 26 * s, 14 * s, (255, 210, 180))

        head_y = y + 78 * s + bob
        arcade.draw_circle_filled(x, head_y, 38 * s, (255, 180, 120))
        ear_wave = math.sin(t * 3) * 3
        arcade.draw_triangle_filled(
            x - 36 * s, head_y + 18 * s,
            x - 12 * s, head_y + 18 * s,
            x - 26 * s + ear_wave, head_y + 60 * s,
            (255, 180, 120)
        )
        arcade.draw_triangle_filled(
            x + 36 * s, head_y + 18 * s,
            x + 12 * s, head_y + 18 * s,
            x + 26 * s - ear_wave, head_y + 60 * s,
            (255, 180, 120)
        )
        arcade.draw_triangle_filled(
            x - 30 * s, head_y + 22 * s,
            x - 18 * s, head_y + 22 * s,
            x - 26 * s + ear_wave, head_y + 52 * s,
            (255, 220, 220)
        )
        arcade.draw_triangle_filled(
            x + 30 * s, head_y + 22 * s,
            x + 18 * s, head_y + 22 * s,
            x + 26 * s - ear_wave, head_y + 52 * s,
            (255, 220, 220)
        )

        arcade.draw_ellipse_filled(x, head_y - 8 * s, 46 * s, 32 * s, (255, 240, 225))

        eye_h = max(2, 12 * s * self.blink)
        arcade.draw_ellipse_filled(x - 15 * s, head_y + 8 * s, 10 * s, eye_h, (40, 25, 30))
        arcade.draw_ellipse_filled(x + 15 * s, head_y + 8 * s, 10 * s, eye_h, (40, 25, 30))
        if self.blink > 0.5:
            arcade.draw_circle_filled(x - 17 * s, head_y + 11 * s, 2.5 * s, (255, 255, 255))
            arcade.draw_circle_filled(x + 13 * s, head_y + 11 * s, 2.5 * s, (255, 255, 255))

        arcade.draw_circle_filled(x, head_y - 10 * s, 4.5 * s, (60, 30, 30))
        arcade.draw_arc_outline(x, head_y - 16 * s, 18 * s, 12 * s, (200, 100, 110), 200, 340, max(1, int(2 * s)))

        for dx in (-1, 1):
            for dy in (-1, 0, 1):
                arcade.draw_line(
                    x + dx * 26 * s, head_y - 12 * s + dy * 5 * s,
                    x + dx * 50 * s, head_y - 12 * s + dy * 8 * s,
                    (255, 230, 210, 200), max(1, int(1.5 * s))
                )


class LoveCard(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        self.t = 0.0
        self.hearts = [Heart() for _ in range(50)]
        self.petals = [Petal() for _ in range(70)]
        self.cat = CuteCat(SCREEN_WIDTH // 2, 240, 1.3)
        self.sparkles = [
            Sparkle(random.uniform(0, SCREEN_WIDTH), random.uniform(0, SCREEN_HEIGHT))
            for _ in range(80)
        ]
        self.replay_rect = None
        self.replay_pressed = 0.0

    def on_update(self, dt):
        self.t += dt
        for h in self.hearts:
            h.update(dt)
        for p in self.petals:
            p.update(dt)
        for s in self.sparkles:
            s.update(dt)
        self.cat.update(dt)
        if self.replay_pressed > 0:
            self.replay_pressed = max(0.0, self.replay_pressed - dt)

    def on_draw(self):
        self.clear()

        # фон — мягкий вертикальный градиент
        for i in range(30):
            t = i / 30
            r = int(35 + 55 * t)
            g = int(20 + 30 * t)
            b = int(70 + 80 * t)
            arcade.draw_lbwh_rectangle_filled(
                0, i * SCREEN_HEIGHT / 30,
                SCREEN_WIDTH, SCREEN_HEIGHT / 30 + 1,
                (r, g, b)
            )

        # свечение в центре
        glow = 0.5 + 0.5 * math.sin(self.t * 1.5)
        arcade.draw_circle_filled(
            SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2,
            380 + 40 * glow, (255, 180, 220, 30)
        )

        # искры
        for s in self.sparkles:
            s.draw()

        # лепестки
        for p in self.petals:
            p.draw()

        # сердечки
        for h in self.hearts:
            h.draw()

        # котёнок
        self.cat.draw()

        # надпись
        pulse = 1.0 + 0.05 * math.sin(self.t * 3)
        arcade.draw_text(
            "Ты — моё чудо",
            SCREEN_WIDTH // 2, SCREEN_HEIGHT - 120,
            (255, 240, 250), int(72 * pulse),
            anchor_x="center", anchor_y="center",
            font_name="Arial", bold=True
        )
        glow_a = 0.5 + 0.5 * math.sin(self.t * 2)
        arcade.draw_text(
            "Ты — моё чудо",
            SCREEN_WIDTH // 2, SCREEN_HEIGHT - 120,
            (255, 200, 230, int(40 + 40 * glow_a)),
            int(84 * pulse),
            anchor_x="center", anchor_y="center",
            font_name="Arial", bold=True
        )

        arcade.draw_text(
            "Спасибо, что ты есть ❤",
            SCREEN_WIDTH // 2, SCREEN_HEIGHT - 190,
            (255, 220, 240), 26,
            anchor_x="center", anchor_y="center",
            font_name="Arial"
        )

        # кнопка "Ещё раз"
        bw, bh = 180, 50
        bx = SCREEN_WIDTH // 2 - bw / 2
        by = 60
        self.replay_rect = (bx, bx + bw, by, by + bh)
        pressed = self.replay_pressed > 0
        col = (120, 200, 140) if pressed else (90, 170, 120)
        arcade.draw_lbwh_rectangle_filled(bx, by, bw, bh, col)
        arcade.draw_lbwh_rectangle_outline(bx, by, bw, bh, (255, 255, 255, 200), 2)
        arcade.draw_text(
            "Ещё раз ❤", SCREEN_WIDTH // 2, by + bh / 2,
            (255, 255, 255), 18,
            anchor_x="center", anchor_y="center",
            font_name="Arial", bold=True
        )

    def on_mouse_press(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT or self.replay_rect is None:
            return
        x1, x2, y1, y2 = self.replay_rect
        if x1 <= x <= x2 and y1 <= y <= y2:
            self.replay_pressed = 0.3
            self.t = 0.0
            self.hearts = [Heart() for _ in range(50)]
            self.petals = [Petal() for _ in range(70)]
            self.sparkles = [
                Sparkle(random.uniform(0, SCREEN_WIDTH), random.uniform(0, SCREEN_HEIGHT))
                for _ in range(80)
            ]
            self.cat.happy = 1.0

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.close()


def main():
    window = LoveCard()
    arcade.run()


if __name__ == "__main__":
    main()