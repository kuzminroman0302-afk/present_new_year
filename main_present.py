import enum

import arcade

SCREEN_WIDTH = 1980
SCREEN_HEIGHT = 1440
SCREEN_TITLE = "С Новым годом, солнышко!"

BG_TOP = arcade.color.DARK_SLATE_BLUE
BG_BOTTOM = arcade.color.LAVENDER_BLUSH
SNOW_COLOR = arcade.color.WHITE
TREE_GREEN = arcade.color.DARK_GREEN
TREE_LIGHT = arcade.color.FOREST_GREEN
GOLD = arcade.color.GOLD
PINK = arcade.color.PINK
LIGHT_PINK = arcade.color.LIGHT_PINK
RED = arcade.color.CRIMSON
CREAM = arcade.color.CORNSILK

PALETTE = [
    (255, 70, 110),
    (255, 110, 150),
    (255, 160, 190),
    (255, 210, 230),
    (255, 120, 90),
    (220, 80, 255),
]
APPEAR_SPEED = 40


def heart_point(t):
    x = 16 * math.sin(t) ** 3
    y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    return x, y


# ===================== ЭЛЕМЕНТЫ ЗИМНЕЙ СЦЕНЫ =====================

class Snowflake:
    def __init__(self):
        self.x = random.uniform(0, SCREEN_WIDTH)
        self.y = random.uniform(0, SCREEN_HEIGHT)
        self.size = random.uniform(1.5, 4.5)
        self.speed_y = random.uniform(0.5, 2.5)
        self.speed_x = random.uniform(-0.7, 0.7)
        self.phase = random.uniform(0, 2 * math.pi)
        self.alpha = random.randint(120, 255)

    def update(self, dt):
        self.y -= self.speed_y * dt * 60
        self.x += self.speed_x * dt * 60
        self.phase += dt * 2
        if self.y < -10:
            self.y = SCREEN_HEIGHT + 10
            self.x = random.uniform(0, SCREEN_WIDTH)
        if self.x < -10:
            self.x = SCREEN_WIDTH + 10
        elif self.x > SCREEN_WIDTH + 10:
            self.x = -10

    def draw(self):
        drift = math.sin(self.phase) * 6
        arcade.draw_circle_filled(self.x + drift, self.y, self.size,
                                  (255, 255, 255, self.alpha))


class Heart:
    def __init__(self):
        self.x = random.uniform(100, SCREEN_WIDTH - 100)
        self.y = random.uniform(50, SCREEN_HEIGHT // 2)
        self.size = random.uniform(8, 16)
        self.speed = random.uniform(0.3, 1.0)
        self.alpha = random.randint(100, 220)
        self.color = random.choice([PINK, LIGHT_PINK, (255, 160, 190)])

    def update(self, dt):
        self.y += self.speed * dt * 30
        if self.y > SCREEN_HEIGHT + 30:
            self.y = -30
            self.x = random.uniform(100, SCREEN_WIDTH - 100)

    def draw(self):
        s = self.size
        c = (*self.color[:3], self.alpha)
        arcade.draw_circle_filled(self.x - s * 0.5, self.y + s * 0.3, s * 0.6, c)
        arcade.draw_circle_filled(self.x + s * 0.5, self.y + s * 0.3, s * 0.6, c)
        arcade.draw_triangle_filled(
            self.x - s * 1.05, self.y + s * 0.1,
            self.x + s * 1.05, self.y + s * 0.1,
            self.x, self.y - s * 1.1,
            c
        )


class Gift:
    def __init__(self, x, y, color, message, action=None):
        self.x = x
        self.y = y
        self.w = 60
        self.h = 50
        self.color = color
        self.message = message
        self.action = action
        self.opened = False
        self.open_time = 0

    def contains(self, x, y):
        return (abs(x - self.x) < self.w / 2 and
                abs(y - self.y) < self.h / 2)

    def open(self):
        if not self.opened:
            self.opened = True
            self.open_time = 0

    def update(self, dt):
        if self.opened:
            self.open_time += dt

    def draw(self):
        arcade.draw_lbwh_rectangle_filled(
            self.x - self.w / 2, self.y - self.h / 2, self.w, self.h, self.color
        )
        arcade.draw_lbwh_rectangle_filled(
            self.x - self.w / 2 - 3, self.y + self.h / 2 - 4,
            self.w + 6, 12, arcade.color.CORNSILK
        )
        arcade.draw_lbwh_rectangle_filled(
            self.x - 4, self.y - self.h / 2, 8, self.h, arcade.color.CRIMSON
        )
        arcade.draw_circle_filled(self.x - 8, self.y + self.h / 2 + 8, 8, arcade.color.CRIMSON)
        arcade.draw_circle_filled(self.x + 8, self.y + self.h / 2 + 8, 8, arcade.color.CRIMSON)
        arcade.draw_circle_filled(self.x, self.y + self.h / 2 + 8, 5, (255, 215, 0))

        if self.opened:
            alpha = min(255, int(self.open_time * 400))
            arcade.draw_text(
                self.message,
                self.x, self.y + self.h / 2 + 50,
                (255, 255, 255, alpha),
                14, anchor_x="center", anchor_y="center",
                bold=True
            )


class DedMoroz:
    def __init__(self, x, y, scale=1.0):
        self.x = x
        self.y = y
        self.scale = scale
        self.t = 0.0
        self.wave = 0.0
        self.blink_timer = 0.0
        self.blink = 1.0

    def update(self, dt):
        self.t += dt
        self.wave = math.sin(self.t * 4.0)

        self.blink_timer += dt
        if self.blink_timer > 3.5:
            self.blink_timer = 0
            self.blink = 0.1
        else:
            self.blink = min(1.0, self.blink + dt * 8)

    def draw(self):
        s = self.scale
        t = self.t

        # Дыхание и покачивание
        breathe = 1.0 + 0.012 * math.sin(t * 2.2)
        s *= breathe
        bob = math.sin(t * 2.0) * 4 * s
        sway = math.sin(t * 1.4) * 2 * s

        x = self.x + sway
        y = self.y

        # Тень
        arcade.draw_ellipse_filled(x, y - 145 * s, 130 * s, 26 * s, (0, 0, 0, 60))
        arcade.draw_ellipse_filled(x, y - 140 * s, 100 * s, 18 * s, (0, 0, 0, 40))

        # Валенки
        arcade.draw_ellipse_filled(x - 28 * s, y - 122 * s, 38 * s, 20 * s, arcade.color.DARK_BROWN)
        arcade.draw_ellipse_filled(x + 28 * s, y - 122 * s, 38 * s, 20 * s, arcade.color.DARK_BROWN)
        # Пушистые носки валенок
        for dx in (-28, 28):
            arcade.draw_circle_filled(x + dx * s, y - 128 * s, 6 * s, (255, 255, 255, 180))

        # Шуба (основная и светлая часть)
        arcade.draw_triangle_filled(x - 62 * s, y - 110 * s, x + 62 * s, y - 110 * s,
                                    x, y + 35 * s + bob, arcade.color.CRIMSON)
        arcade.draw_triangle_filled(x - 42 * s, y - 60 * s + bob * 0.3, x + 42 * s, y - 60 * s + bob * 0.3,
                                    x, y + 35 * s + bob, arcade.color.FIREBRICK)

        # Пушистая опушка шубы
        for i in range(9):
            fx = x - 62 * s + i * 15.5 * s
            arcade.draw_circle_filled(fx, y - 110 * s, 5 * s, (255, 255, 255, 200))

        # Рукава
        # Левая рука (опущена)
        arcade.draw_line(x - 50 * s, y - 20 * s + bob * 0.5, x - 85 * s, y - 75 * s + bob * 0.3,
                         arcade.color.CRIMSON, int(18 * s))
        arcade.draw_circle_filled(x - 88 * s, y - 80 * s + bob * 0.3, 12 * s, arcade.color.WHITE)
        # Пушистая рукавичка
        arcade.draw_circle_filled(x - 88 * s, y - 80 * s + bob * 0.3, 5 * s, (255, 255, 255, 200))

        # Правая рука (машет)
        hand_x = x + 85 * s + self.wave * 18 * s
        hand_y = y - 10 * s + bob * 0.5 + self.wave * 12 * s
        arcade.draw_line(x + 50 * s, y - 20 * s + bob * 0.5, hand_x, hand_y,
                         arcade.color.CRIMSON, int(18 * s))
        arcade.draw_circle_filled(hand_x, hand_y, 12 * s, arcade.color.WHITE)
        arcade.draw_circle_filled(hand_x, hand_y, 5 * s, (255, 255, 255, 200))

        # Мешок с подарками
        bag_x = x - 95 * s
        bag_y = y - 40 * s + bob * 0.2
        arcade.draw_ellipse_filled(bag_x, bag_y, 62 * s, 72 * s, arcade.color.SADDLE_BROWN)
        arcade.draw_ellipse_filled(bag_x - 8 * s, bag_y + 10 * s, 36 * s, 44 * s, arcade.color.PERU)
        arcade.draw_line(bag_x + 10 * s, bag_y + 34 * s, x - 40 * s, y + 10 * s + bob * 0.4,
                         arcade.color.BLACK, int(4 * s))
        # Заплатка на мешке
        arcade.draw_lbwh_rectangle_filled(bag_x - 16 * s, bag_y - 10 * s, 16 * s, 14 * s,
                                          (200, 150, 100))

        # Пояс
        arcade.draw_line(x - 55 * s, y - 72 * s + bob * 0.4, x + 55 * s, y - 72 * s + bob * 0.4,
                         arcade.color.BLACK, int(10 * s))
        arcade.draw_circle_filled(x, y - 72 * s + bob * 0.4, 7 * s, (255, 215, 0))
        # Блик на пряжке
        arcade.draw_circle_filled(x - 2 * s, y - 70 * s + bob * 0.4, 2.5 * s, (255, 250, 200))

        # Голова
        head_y = y + 62 * s + bob
        arcade.draw_circle_filled(x, head_y, 34 * s, (255, 220, 185))

        # Румянец
        arcade.draw_circle_filled(x - 20 * s, head_y - 6 * s, 9 * s, (255, 160, 160, 180))
        arcade.draw_circle_filled(x + 20 * s, head_y - 6 * s, 9 * s, (255, 160, 160, 180))

        # Глаза с морганием
        eye_h = max(2, 8 * s * self.blink)
        arcade.draw_ellipse_filled(x - 12 * s, head_y + 6 * s, 8 * s, eye_h, arcade.color.BLACK)
        arcade.draw_ellipse_filled(x + 12 * s, head_y + 6 * s, 8 * s, eye_h, arcade.color.BLACK)
        if self.blink > 0.5:
            arcade.draw_circle_filled(x - 13 * s, head_y + 7.5 * s, 1.5 * s, arcade.color.WHITE)
            arcade.draw_circle_filled(x + 11 * s, head_y + 7.5 * s, 1.5 * s, arcade.color.WHITE)

        # Брови
        arcade.draw_arc_outline(x - 12 * s, head_y + 16 * s, 10 * s, 5 * s,
                                (200, 180, 170), 20, 160, max(1, int(2 * s)))
        arcade.draw_arc_outline(x + 12 * s, head_y + 16 * s, 10 * s, 5 * s,
                                (200, 180, 170), 20, 160, max(1, int(2 * s)))

        # Борода
        arcade.draw_ellipse_filled(x, head_y - 48 * s, 62 * s, 76 * s, arcade.color.WHITE)
        arcade.draw_triangle_filled(x - 26 * s, head_y - 60 * s, x + 26 * s, head_y - 60 * s,
                                    x, head_y - 105 * s, arcade.color.WHITE)
        # Пушистость бороды
        for i in range(7):
            bx = x - 30 * s + i * 10 * s
            by = head_y - 70 * s - (i % 3) * 6 * s
            arcade.draw_circle_filled(bx, by, 7 * s, (255, 255, 255, 200))

        # Усы
        arcade.draw_ellipse_filled(x - 14 * s, head_y - 14 * s, 26 * s, 14 * s, arcade.color.WHITE)
        arcade.draw_ellipse_filled(x + 14 * s, head_y - 14 * s, 26 * s, 14 * s, arcade.color.WHITE)

        # Шапка
        arcade.draw_triangle_filled(x - 36 * s, head_y + 24 * s, x + 36 * s, head_y + 24 * s,
                                    x + 8 * s, head_y + 82 * s + self.wave * 4 * s,
                                    arcade.color.CRIMSON)
        arcade.draw_lbwh_rectangle_filled(x - 40 * s, head_y + 16 * s, 80 * s, 14 * s, arcade.color.WHITE)
        # Пушистая оторочка
        for i in range(7):
            fx = x - 40 * s + i * 13 * s
            arcade.draw_circle_filled(fx, head_y + 20 * s, 5 * s, (255, 255, 255, 200))

        # Помпон
        arcade.draw_circle_filled(x + 12 * s, head_y + 86 * s + self.wave * 4 * s, 10 * s, arcade.color.WHITE)
        arcade.draw_circle_filled(x + 10 * s, head_y + 88 * s + self.wave * 4 * s, 4 * s, (255, 255, 255, 180))

        # Пар изо рта
        puff = (math.sin(t * 2.5) + 1) / 2
        if puff > 0.3:
            arcade.draw_circle_filled(x + 30 * s, head_y - 22 * s, 5 * s * puff,
                                      (255, 255, 255, int(90 * puff)))
            arcade.draw_circle_filled(x + 40 * s, head_y - 16 * s, 4 * s * puff,
                                      (255, 255, 255, int(60 * puff)))


class Snowman:
    MESSAGES = [
        "Привет!",
        "С Новым годом!",
        "Как дела?",
        "Улыбнись!",
        "Ты супер!",
    ]

    def __init__(self, x, y, scale=1.0):
        self.x = x
        self.y = y
        self.scale = scale
        self.t = 0.0
        self.happy = 0.0
        self.wave = 0.0
        self.message = ""
        self.message_timer = 0.0
        self.blink_timer = 0.0
        self.blink = 1.0

    def contains(self, x, y):
        return (abs(x - self.x) < 55 * self.scale and
                abs(y - self.y - 60 * self.scale) < 110 * self.scale)

    def hit(self):
        self.happy = 1.0
        self.message = random.choice(self.MESSAGES)
        self.message_timer = 1.5

    def update(self, dt):
        self.t += dt
        if self.happy > 0:
            self.happy = max(0.0, self.happy - dt * 1.5)
        if self.message_timer > 0:
            self.message_timer = max(0.0, self.message_timer - dt * 0.7)
        self.wave = math.sin(self.t * 4) * 0.5 + 0.5

        self.blink_timer += dt
        if self.blink_timer > 3.5:
            self.blink_timer = 0
            self.blink = 0.1
        else:
            self.blink = min(1.0, self.blink + dt * 8)

    def draw(self):
        s = self.scale
        t = self.t

        # Дыхание и покачивание
        breathe = 1.0 + 0.015 * math.sin(t * 2.2)
        s *= breathe
        sway = math.sin(t * 1.6) * 4
        x = self.x + sway
        y = self.y + math.sin(t * 1.8) * 3
        bob = math.sin(t * 2) * 3

        # Тень
        arcade.draw_ellipse_filled(x, self.y - 5, 120 * s, 20 * s, (0, 0, 0, 50))
        arcade.draw_ellipse_filled(x, self.y - 8, 90 * s, 14 * s, (0, 0, 0, 30))

        # Нижний ком
        arcade.draw_circle_filled(x, y + 35 * s, 45 * s, (255, 255, 255))
        # Средний ком
        arcade.draw_circle_filled(x, y + 95 * s, 35 * s, (255, 255, 255))
        # Верхний ком (голова)
        head_y = y + 150 * s + bob
        arcade.draw_circle_filled(x, head_y, 28 * s, (255, 255, 255))

        # Снежинки/блики на комьях
        for (bx, by, br) in [
            (x - 20 * s, y + 45 * s, 4 * s),
            (x + 25 * s, y + 20 * s, 3 * s),
            (x - 12 * s, y + 105 * s, 3 * s),
            (x + 15 * s, y + 90 * s, 2.5 * s),
        ]:
            arcade.draw_circle_filled(bx, by, br, (220, 240, 255, 180))

        # Пуговицы
        for by in (y + 30 * s, y + 45 * s, y + 95 * s):
            arcade.draw_circle_filled(x, by, 4 * s, (40, 40, 60))
            arcade.draw_circle_filled(x - 1 * s, by + 1 * s, 1.5 * s, (255, 255, 255, 150))

        # Глаза с морганием
        eye_h = max(2, 8 * s * self.blink)
        arcade.draw_ellipse_filled(x - 10 * s, head_y + 5 * s, 8 * s, eye_h, (30, 20, 30))
        arcade.draw_ellipse_filled(x + 10 * s, head_y + 5 * s, 8 * s, eye_h, (30, 20, 30))
        if self.blink > 0.5:
            arcade.draw_circle_filled(x - 11 * s, head_y + 7 * s, 2 * s, arcade.color.WHITE)
            arcade.draw_circle_filled(x + 9 * s, head_y + 7 * s, 2 * s, arcade.color.WHITE)

        # Морковка-нос
        arcade.draw_triangle_filled(
            x, head_y - 2 * s,
            x, head_y - 8 * s,
               x + 24 * s, head_y - 5 * s,
            (255, 140, 60)
        )
        # Полосочки на морковке
        for i in range(3):
            arcade.draw_line(
                x + (6 + i * 6) * s, head_y - 5 * s - i * 0.5 * s,
                x + (6 + i * 6) * s, head_y - 3 * s + i * 0.5 * s,
                (200, 100, 40), max(1, int(1.5 * s))
            )

        # Улыбка из точек
        for dx in (-8, -4, 0, 4, 8):
            arcade.draw_circle_filled(x + dx * s, head_y - 12 * s + abs(dx) * 0.2 * s, 2 * s, (30, 20, 30))

        # Ведро на голове
        arcade.draw_triangle_filled(
            x - 20 * s, head_y + 18 * s,
            x + 20 * s, head_y + 18 * s,
            x + 10 * s, head_y + 55 * s,
            (120, 140, 170)
        )
        arcade.draw_triangle_filled(
            x - 22 * s, head_y + 16 * s,
            x + 22 * s, head_y + 16 * s,
            x + 22 * s, head_y + 22 * s,
            (150, 170, 200)
        )
        # Блик на ведре
        arcade.draw_line(
            x - 10 * s, head_y + 22 * s,
            x + 4 * s, head_y + 50 * s,
            (200, 220, 240, 180), max(1, int(2 * s))
        )

        # Шарфик
        arcade.draw_lbwh_rectangle_filled(
            x - 32 * s, head_y - 30 * s, 64 * s, 12 * s, (220, 50, 70)
        )
        arcade.draw_lbwh_rectangle_filled(
            x + 18 * s, head_y - 60 * s, 14 * s, 40 * s, (220, 50, 70)
        )
        # Полосочки на шарфике
        for i in range(4):
            arcade.draw_lbwh_rectangle_filled(
                x + 18 * s, head_y - 55 * s + i * 10 * s, 14 * s, 4 * s,
                (255, 200, 200, 180)
            )
        # Пушистый кончик шарфика
        arcade.draw_circle_filled(x + 25 * s, head_y - 62 * s, 7 * s, (255, 200, 200))

        # Ручки-палочки с пушистыми рукавичками
        arm_wave = self.wave * 20 * self.happy
        arcade.draw_line(x - 40 * s, y + 95 * s, x - 80 * s, y + 120 * s - arm_wave,
                         (120, 80, 50), max(2, int(5 * s)))
        arcade.draw_line(x + 40 * s, y + 95 * s, x + 80 * s, y + 120 * s + arm_wave,
                         (120, 80, 50), max(2, int(5 * s)))
        # Рукавички
        arcade.draw_circle_filled(x - 80 * s, y + 120 * s - arm_wave, 7 * s, (255, 200, 200))
        arcade.draw_circle_filled(x + 80 * s, y + 120 * s + arm_wave, 7 * s, (255, 200, 200))

        # Всплывающее сообщение
        if self.message_timer > 0:
            alpha = int(255 * min(1.0, self.message_timer))
            arcade.draw_text(
                self.message,
                x, head_y + 75 * s + (1.5 - self.message_timer) * 20,
                (255, 255, 255, alpha), 18,
                anchor_x="center", anchor_y="center",
                font_name="Arial", bold=True
            )


class SnowmanView(arcade.View):
    """Полноэкранный вид со снеговиком и надписью «Это я»."""

    def __init__(self):
        super().__init__()
        self.t = 0.0
        self.snowman = Snowman(SCREEN_WIDTH // 2, 160, scale=2.2)
        self.snowflakes = []
        self._init_flakes()

    def _init_flakes(self):
        for _ in range(90):
            self.snowflakes.append({
                "x": random.uniform(0, SCREEN_WIDTH),
                "y": random.uniform(0, SCREEN_HEIGHT),
                "size": random.uniform(1.5, 4.5),
                "phase": random.uniform(0, 2 * math.pi),
                "speed": random.uniform(0.4, 1.8),
            })

    def on_show_view(self):
        arcade.set_background_color((20, 15, 45))

    def on_update(self, dt):
        self.t += dt
        for s in self.snowflakes:
            s["phase"] += s["speed"] * dt
        self.snowman.update(dt)

    def on_draw(self):
        self.clear()

        for i in range(30):
            t = i / 30
            r = int(20 + 40 * t)
            g = int(15 + 40 * t)
            b = int(45 + 80 * t)
            arcade.draw_lbwh_rectangle_filled(0, i * SCREEN_HEIGHT / 30,
                                              SCREEN_WIDTH, SCREEN_HEIGHT / 30 + 1,
                                              (r, g, b))

        for s in self.snowflakes:
            pulse = 0.5 + 0.5 * math.sin(s["phase"])
            arcade.draw_circle_filled(s["x"], s["y"], s["size"] * pulse,
                                      (255, 255, 255, int(170 * pulse)))

        self.snowman.draw()

        pulse = 1.0 + 0.05 * math.sin(self.t * 3)
        arcade.draw_text("...(я не умею говорить)", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 120,
                         (255, 240, 250), int(84 * pulse),
                         anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)
        arcade.draw_text("❄", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 210,
                         (200, 230, 255), int(64 * pulse),
                         anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)

        arcade.draw_lbwh_rectangle_filled(20, SCREEN_HEIGHT - 60, 130, 40, (60, 20, 80, 220))
        arcade.draw_lbwh_rectangle_outline(20, SCREEN_HEIGHT - 60, 130, 40, (255, 180, 220), 2)
        arcade.draw_text("← Назад", 85, SCREEN_HEIGHT - 40, (255, 220, 240), 16,
                         anchor_x="center", anchor_y="center", font_name="Arial", bold=True)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            if 20 <= x <= 150 and SCREEN_HEIGHT - 60 <= y <= SCREEN_HEIGHT - 20:
                self.window.show_view(self.window.winter)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.window.winter)


class DedMorozView(arcade.View):
    """Полноэкранный вид с Дедом Морозом и надписью «А это я»."""

    def __init__(self):
        super().__init__()
        self.t = 0.0
        self.ded = DedMoroz(SCREEN_WIDTH // 2, 260, scale=2.2)
        self.stars = []
        self._init_stars()

    def _init_stars(self):
        for _ in range(90):
            self.stars.append({
                "x": random.uniform(0, SCREEN_WIDTH),
                "y": random.uniform(0, SCREEN_HEIGHT),
                "size": random.uniform(1.5, 4.5),
                "phase": random.uniform(0, 2 * math.pi),
                "speed": random.uniform(0.4, 1.8),
            })

    def on_show_view(self):
        arcade.set_background_color((30, 10, 30))

    def on_update(self, dt):
        self.t += dt
        for s in self.stars:
            s["phase"] += s["speed"] * dt
        self.ded.update(dt)

    def on_draw(self):
        self.clear()

        for i in range(30):
            t = i / 30
            r = int(30 + 50 * t)
            g = int(10 + 30 * t)
            b = int(30 + 70 * t)
            arcade.draw_lbwh_rectangle_filled(0, i * SCREEN_HEIGHT / 30,
                                              SCREEN_WIDTH, SCREEN_HEIGHT / 30 + 1,
                                              (r, g, b))

        for s in self.stars:
            pulse = 0.5 + 0.5 * math.sin(s["phase"])
            arcade.draw_circle_filled(s["x"], s["y"], s["size"] * pulse,
                                      (255, 255, 255, int(170 * pulse)))

        self.ded.draw()

        pulse = 1.0 + 0.05 * math.sin(self.t * 3)
        arcade.draw_text("Хо-хо-хо!", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 120,
                         (255, 240, 250), int(84 * pulse),
                         anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)
        arcade.draw_text("🎅", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 210,
                         (255, 200, 150), int(64 * pulse),
                         anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)

        arcade.draw_lbwh_rectangle_filled(20, SCREEN_HEIGHT - 60, 130, 40, (60, 20, 80, 220))
        arcade.draw_lbwh_rectangle_outline(20, SCREEN_HEIGHT - 60, 130, 40, (255, 180, 220), 2)
        arcade.draw_text("← Назад", 85, SCREEN_HEIGHT - 40, (255, 220, 240), 16,
                         anchor_x="center", anchor_y="center", font_name="Arial", bold=True)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            if 20 <= x <= 150 and SCREEN_HEIGHT - 60 <= y <= SCREEN_HEIGHT - 20:
                self.window.show_view(self.window.winter)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.window.winter)


class Bird:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.t = 0.0
        self.base_y = y
        self.phase = random.uniform(0, 2 * math.pi)
        self.speed = random.uniform(0.5, 1.5)
        self.dir = random.choice([-1, 1])
        self.target_x = x

    def update(self, dt):
        self.t += dt
        self.phase += dt * 2

        if abs(self.x - self.target_x) < 5:
            self.target_x = random.uniform(self.x - 60, self.x + 60)
            self.dir *= -1
        else:
            self.x += self.dir * self.speed * 30 * dt

        self.y = self.base_y + math.sin(self.phase) * 6

    def draw(self):
        arcade.draw_ellipse_filled(self.x, self.y, 18, 12, (255, 220, 100))
        arcade.draw_circle_filled(self.x + 10, self.y + 4, 7, (255, 220, 100))
        arcade.draw_triangle_filled(
            self.x + 16, self.y + 4,
            self.x + 16, self.y + 1,
            self.x + 24, self.y + 2,
            (255, 140, 60)
        )
        arcade.draw_circle_filled(self.x + 12, self.y + 5, 2, (30, 20, 30))
        wing = math.sin(self.t * 8) * 6
        arcade.draw_ellipse_filled(self.x - 2, self.y + wing * 0.5, 10, 6, (220, 180, 80))
        arcade.draw_triangle_filled(
            self.x - 8, self.y,
            self.x - 14, self.y + 4,
            self.x - 14, self.y - 4,
            (220, 180, 80)
        )


class TreeBall:
    MESSAGES = [
        "Ты сияешь ярче всех!",
        "Пусть сбудутся мечты!",
        "Улыбнись — ты прекрасна!",
        "Волшебного года!",
        "Ты — моё чудо!",
        "Счастья каждый день!",
        "Пусть всё получится!",
        "Ты самая лучшая!",
        "Пусть сердце поёт!",
        "Свети, как эта звезда!",
    ]

    def __init__(self, x, y, radius, color):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.t = 0.0
        self.bounce = 0.0
        self.flash = 0.0
        self.ring = 0.0
        self.message = random.choice(self.MESSAGES)
        self.message_timer = 0.0
        self.particles = []
        self.phase = random.uniform(0, 2 * math.pi)

    def contains(self, x, y):
        return math.hypot(x - self.x, y - self.y) <= self.radius + 6

    def hit(self):
        self.bounce = 1.0
        self.flash = 1.0
        self.ring = 1.0
        self.message_timer = 1.5
        self.message = random.choice(self.MESSAGES)
        for _ in range(12):
            ang = random.uniform(0, 2 * math.pi)
            sp = random.uniform(60, 180)
            self.particles.append({
                "x": self.x,
                "y": self.y,
                "vx": math.cos(ang) * sp,
                "vy": math.sin(ang) * sp,
                "life": random.uniform(0.4, 0.9),
                "max_life": 0.9,
                "size": random.uniform(2, 5),
                "color": random.choice([
                    (255, 230, 120), (255, 180, 220),
                    (180, 220, 255), (255, 255, 255)
                ])
            })

    def update(self, dt):
        self.t += dt
        self.phase += dt * 2

        if self.bounce > 0:
            self.bounce = max(0.0, self.bounce - dt * 2.0)
        if self.flash > 0:
            self.flash = max(0.0, self.flash - dt * 2.5)
        if self.ring > 0:
            self.ring = max(0.0, self.ring - dt * 2.0)
        if self.message_timer > 0:
            self.message_timer = max(0.0, self.message_timer - dt * 0.7)

        for p in self.particles:
            p["x"] += p["vx"] * dt
            p["y"] += p["vy"] * dt
            p["vy"] -= 200 * dt
            p["life"] -= dt
        self.particles = [p for p in self.particles if p["life"] > 0]

    def draw(self):
        r = self.radius
        x = self.x
        y = self.y - math.sin(self.bounce * math.pi) * 18
        shimmer = 0.7 + 0.3 * math.sin(self.t * 3 + self.phase)

        if self.ring > 0:
            ring_r = r + (1 - self.ring) * 50
            arcade.draw_circle_outline(
                x, y, ring_r,
                (255, 255, 255, int(180 * self.ring)), 3
            )

        glow_alpha = int(60 + 40 * shimmer + 80 * self.flash)
        arcade.draw_circle_filled(x, y, r * 1.6, (*self.color, min(180, glow_alpha)))

        base = self.color
        if self.flash > 0:
            k = self.flash
            base = (
                min(255, int(base[0] + 80 * k)),
                min(255, int(base[1] + 80 * k)),
                min(255, int(base[2] + 80 * k)),
            )
        arcade.draw_circle_filled(x, y, r, base)
        arcade.draw_circle_outline(x, y, r, arcade.color.WHITE, 2)

        arcade.draw_circle_filled(x - r * 0.3, y + r * 0.3, r * 0.28,
                                  (255, 255, 255, 200))

        arcade.draw_circle_outline(x, y + r + 4, r * 0.25, (255, 215, 80), 2)

        for p in self.particles:
            k = p["life"] / p["max_life"]
            arcade.draw_circle_filled(p["x"], p["y"], p["size"] * k,
                                      (*p["color"], int(255 * k)))
            arcade.draw_circle_filled(p["x"], p["y"], p["size"] * k * 2,
                                      (*p["color"], int(60 * k)))

        if self.message_timer > 0:
            alpha = int(255 * min(1.0, self.message_timer))
            arcade.draw_text(
                self.message,
                x, y + r + 35 + (1.5 - self.message_timer) * 20,
                (255, 255, 255, alpha), 16,
                anchor_x="center", anchor_y="center",
                font_name="Arial", bold=True
            )


class CuteFox:
    def __init__(self, x, y, scale=1.0):
        self.x = x
        self.y = y
        self.scale = scale
        self.t = 0.0
        self.happy = 0.0

    def contains(self, x, y):
        return (abs(x - self.x) < 55 * self.scale and
                abs(y - self.y - 40 * self.scale) < 85 * self.scale)

    def hit(self):
        self.happy = 1.0

    def update(self, dt):
        self.t += dt
        if self.happy > 0:
            self.happy = max(0.0, self.happy - dt * 2)

    def draw(self):
        s = self.scale
        x = self.x
        y = self.y + math.sin(self.t * 2) * 3

        arcade.draw_ellipse_filled(x, self.y - 10, 110 * s, 20 * s, (0, 0, 0, 50))

        tail_wave = math.sin(self.t * 4) * 20
        arcade.draw_line(x + 40 * s, y + 10 * s,
                         x + 95 * s, y + 40 * s + tail_wave,
                         (255, 140, 60), max(2, int(14 * s)))
        arcade.draw_circle_filled(x + 95 * s, y + 40 * s + tail_wave,
                                  12 * s, (255, 230, 200))

        arcade.draw_ellipse_filled(x, y + 25 * s, 70 * s, 60 * s, (255, 140, 60))
        arcade.draw_ellipse_filled(x, y + 20 * s, 45 * s, 40 * s, (255, 220, 190))

        arcade.draw_ellipse_filled(x - 20 * s, y, 26 * s, 14 * s, (255, 200, 160))
        arcade.draw_ellipse_filled(x + 20 * s, y, 26 * s, 14 * s, (255, 200, 160))

        head_y = y + 65 * s + math.sin(self.t * 2) * 2
        arcade.draw_circle_filled(x, head_y, 35 * s, (255, 140, 60))

        arcade.draw_triangle_filled(
            x - 35 * s, head_y + 15 * s,
            x - 10 * s, head_y + 15 * s,
            x - 25 * s, head_y + 55 * s,
            (255, 140, 60)
        )
        arcade.draw_triangle_filled(
            x + 35 * s, head_y + 15 * s,
            x + 10 * s, head_y + 15 * s,
            x + 25 * s, head_y + 55 * s,
            (255, 140, 60)
        )
        arcade.draw_triangle_filled(
            x - 30 * s, head_y + 18 * s,
            x - 15 * s, head_y + 18 * s,
            x - 24 * s, head_y + 47 * s,
            (255, 220, 220)
        )
        arcade.draw_triangle_filled(
            x + 30 * s, head_y + 18 * s,
            x + 15 * s, head_y + 18 * s,
            x + 24 * s, head_y + 47 * s,
            (255, 220, 220)
        )

        arcade.draw_ellipse_filled(x, head_y - 5 * s, 40 * s, 28 * s, (255, 230, 210))

        blink = 1.0
        if math.sin(self.t * 1.2) > 0.97:
            blink = 0.15
        arcade.draw_ellipse_filled(x - 13 * s, head_y + 5 * s, 9 * s, 10 * s * blink, (30, 20, 30))
        arcade.draw_ellipse_filled(x + 13 * s, head_y + 5 * s, 9 * s, 10 * s * blink, (30, 20, 30))

        arcade.draw_circle_filled(x, head_y - 8 * s, 4 * s, (60, 30, 30))

        arcade.draw_arc_outline(x, head_y - 14 * s, 16 * s, 10 * s,
                                (200, 100, 100), 200, 340, max(1, int(2 * s)))

        arcade.draw_arc_outline(x - 13 * s, head_y + 16 * s, 12 * s, 6 * s,
                                (180, 90, 40), 20, 160, max(1, int(2 * s)))
        arcade.draw_arc_outline(x + 13 * s, head_y + 16 * s, 12 * s, 6 * s,
                                (180, 90, 40), 20, 160, max(1, int(2 * s)))


class FoxView(arcade.View):
    def __init__(self):
        super().__init__()
        self.t = 0.0
        self.hearts = []
        self.stars = []
        self._init_stars()
        self.blink_timer = 0.0
        self.blink = 1.0

    def _init_stars(self):
        for _ in range(90):
            self.stars.append({
                "x": random.uniform(0, SCREEN_WIDTH),
                "y": random.uniform(0, SCREEN_HEIGHT),
                "size": random.uniform(1.5, 4.5),
                "phase": random.uniform(0, 2 * math.pi),
                "speed": random.uniform(0.4, 1.8),
            })

    def on_show_view(self):
        arcade.set_background_color((30, 15, 40))

    def on_update(self, dt):
        self.t += dt

        for s in self.stars:
            s["phase"] += s["speed"] * dt

        for h in self.hearts:
            h["y"] += h["vy"] * dt
            h["x"] += h["vx"] * dt
            h["life"] -= dt
        self.hearts = [h for h in self.hearts if h["life"] > 0]

        if random.random() < 0.06:
            self.hearts.append({
                "x": SCREEN_WIDTH // 2 + random.uniform(-220, 220),
                "y": SCREEN_HEIGHT // 2 + 80,
                "vx": random.uniform(-25, 25),
                "vy": random.uniform(50, 110),
                "life": random.uniform(1.5, 3.0),
                "max_life": 3.0,
                "size": random.uniform(8, 16),
                "color": random.choice([
                    (255, 120, 160), (255, 180, 210), (255, 220, 230)
                ])
            })

        self.blink_timer += dt
        if self.blink_timer > 3.2:
            self.blink_timer = 0
            self.blink = 0.1
        else:
            self.blink = min(1.0, self.blink + dt * 8)

    def _draw_fox(self, cx, cy, scale):
        s = scale
        t = self.t

        # Дыхание
        breathe = 1.0 + 0.015 * math.sin(t * 2.2)
        s *= breathe
        sway = math.sin(t * 1.6) * 6

        x = cx + sway
        y = cy + math.sin(t * 1.8) * 4

        # Свечение
        glow = 0.5 + 0.5 * math.sin(t * 2)
        arcade.draw_circle_filled(x, y + 30 * s, 165 * s,
                                  (255, 200, 150, int(28 + 18 * glow)))

        # Тень
        arcade.draw_ellipse_filled(x, y - 75 * s, 230 * s, 42 * s, (0, 0, 0, 70))

        # Хвост: 3 сегмента + пушистый кончик
        tail_wave1 = math.sin(t * 4) * 28
        tail_wave2 = math.sin(t * 4 + 1) * 24
        tail_wave3 = math.sin(t * 4 + 2) * 18
        arcade.draw_line(x + 45 * s, y + 20 * s,
                         x + 95 * s, y + 55 * s + tail_wave1,
                         (255, 140, 60), max(2, int(20 * s)))
        arcade.draw_line(x + 95 * s, y + 55 * s + tail_wave1,
                         x + 135 * s, y + 90 * s + tail_wave2,
                         (255, 140, 60), max(2, int(18 * s)))
        arcade.draw_line(x + 135 * s, y + 90 * s + tail_wave2,
                         x + 170 * s, y + 115 * s + tail_wave3,
                         (255, 160, 80), max(2, int(14 * s)))
        # Белый кончик
        arcade.draw_circle_filled(x + 170 * s, y + 115 * s + tail_wave3,
                                  18 * s, (255, 240, 220))
        arcade.draw_circle_filled(x + 178 * s, y + 122 * s + tail_wave3,
                                  12 * s, (255, 255, 255))
        # Пушистость хвоста
        for i in range(4):
            tx = x + (70 + i * 25) * s
            ty = y + (40 + i * 18) * s + tail_wave1 * (1 - i / 5)
            arcade.draw_circle_filled(tx, ty, 7 * s, (255, 200, 150, 180))

        # Тело
        arcade.draw_ellipse_filled(x, y + 45 * s, 140 * s, 110 * s, (255, 140, 60))
        arcade.draw_ellipse_filled(x, y + 35 * s, 90 * s, 75 * s, (255, 220, 190))

        # Шерстинки на теле
        for i in range(5):
            fx = x - 50 * s + i * 25 * s
            fy = y + 80 * s + math.sin(t * 3 + i) * 2 * s
            arcade.draw_line(fx, fy, fx, fy + 10 * s, (255, 180, 120, 180), 2)

        # Лапки с подушечками
        step = math.sin(t * 3) * 3
        arcade.draw_ellipse_filled(x - 40 * s, y + step * s, 52 * s, 28 * s, (255, 200, 160))
        arcade.draw_ellipse_filled(x + 40 * s, y - step * s, 52 * s, 28 * s, (255, 200, 160))
        for dx in (-40, 40):
            arcade.draw_circle_filled(x + dx * s, y - 5 * s, 5 * s, (255, 150, 180))
            for k in (-1, 0, 1):
                arcade.draw_circle_filled(x + dx * s + k * 6 * s, y - 10 * s, 2.5 * s, (255, 180, 200))

        # Голова
        head_y = y + 120 * s + math.sin(t * 2) * 5
        arcade.draw_circle_filled(x, head_y, 70 * s, (255, 140, 60))

        # Ушки с внутренней частью и покачиванием
        ear_wave = math.sin(t * 3) * 4
        arcade.draw_triangle_filled(
            x - 70 * s, head_y + 25 * s,
            x - 20 * s, head_y + 25 * s,
            x - 50 * s + ear_wave, head_y + 105 * s,
            (255, 140, 60)
        )
        arcade.draw_triangle_filled(
            x + 70 * s, head_y + 25 * s,
            x + 20 * s, head_y + 25 * s,
            x + 50 * s - ear_wave, head_y + 105 * s,
            (255, 140, 60)
        )
        arcade.draw_triangle_filled(
            x - 60 * s, head_y + 30 * s,
            x - 30 * s, head_y + 30 * s,
            x - 48 * s + ear_wave, head_y + 90 * s,
            (255, 220, 220)
        )
        arcade.draw_triangle_filled(
            x + 60 * s, head_y + 30 * s,
            x + 30 * s, head_y + 30 * s,
            x + 48 * s - ear_wave, head_y + 90 * s,
            (255, 220, 220)
        )

        # Мордочка
        arcade.draw_ellipse_filled(x, head_y - 10 * s, 80 * s, 56 * s, (255, 230, 210))

        # Пушистые щёчки
        arcade.draw_circle_filled(x - 45 * s, head_y - 10 * s, 12 * s, (255, 200, 200, 200))
        arcade.draw_circle_filled(x + 45 * s, head_y - 10 * s, 12 * s, (255, 200, 200, 200))
        arcade.draw_circle_filled(x - 45 * s, head_y - 10 * s, 7 * s, (255, 150, 170, 200))
        arcade.draw_circle_filled(x + 45 * s, head_y - 10 * s, 7 * s, (255, 150, 170, 200))

        # Глаза с бликами
        eye_w = 18 * s
        eye_h = max(2, 20 * s * self.blink)
        arcade.draw_ellipse_filled(x - 26 * s, head_y + 10 * s, eye_w, eye_h, (30, 20, 30))
        arcade.draw_ellipse_filled(x + 26 * s, head_y + 10 * s, eye_w, eye_h, (30, 20, 30))
        if self.blink > 0.5:
            arcade.draw_circle_filled(x - 30 * s, head_y + 16 * s, 4 * s, arcade.color.WHITE)
            arcade.draw_circle_filled(x + 22 * s, head_y + 16 * s, 4 * s, arcade.color.WHITE)
            arcade.draw_circle_filled(x - 24 * s, head_y + 10 * s, 2 * s, (255, 255, 255, 180))
            arcade.draw_circle_filled(x + 28 * s, head_y + 10 * s, 2 * s, (255, 255, 255, 180))

        # Брови
        arcade.draw_arc_outline(x - 26 * s, head_y + 30 * s, 16 * s, 8 * s,
                                (200, 100, 60), 20, 160, max(1, int(2 * s)))
        arcade.draw_arc_outline(x + 26 * s, head_y + 30 * s, 16 * s, 8 * s,
                                (200, 100, 60), 20, 160, max(1, int(2 * s)))

        # Носик и ротик
        arcade.draw_circle_filled(x, head_y - 16 * s, 7 * s, (60, 30, 30))
        arcade.draw_arc_outline(x, head_y - 28 * s, 30 * s, 18 * s,
                                (200, 100, 100), 200, 340, max(2, int(3 * s)))

        # Усики
        for dx in (-1, 1):
            for dy in (-1, 0, 1):
                arcade.draw_line(
                    x + dx * 30 * s, head_y - 18 * s + dy * 6 * s,
                    x + dx * 60 * s, head_y - 18 * s + dy * 10 * s,
                    (255, 230, 210, 180), max(1, int(2 * s))
                )

    def on_draw(self):
        self.clear()

        # Фон
        for i in range(30):
            t = i / 30
            r = int(30 + 40 * t)
            g = int(15 + 30 * t)
            b = int(40 + 80 * t)
            arcade.draw_lbwh_rectangle_filled(0, i * SCREEN_HEIGHT / 30,
                                              SCREEN_WIDTH, SCREEN_HEIGHT / 30 + 1,
                                              (r, g, b))

        # Звёзды
        for s in self.stars:
            pulse = 0.5 + 0.5 * math.sin(s["phase"])
            arcade.draw_circle_filled(s["x"], s["y"], s["size"] * pulse,
                                      (255, 255, 255, int(170 * pulse)))

        # Лисёнок полностью в нижней части экрана
        cx = SCREEN_WIDTH // 2
        cy = 160  # нижняя часть
        self._draw_fox(cx, cy, 2.2)  # масштаб уменьшен, чтобы влез

        # Сердечки (поднимаются вверх от лисёнка)
        for h in self.hearts:
            k = h["life"] / h["max_life"]
            ss = h["size"] * k
            c = (*h["color"], int(255 * k))
            arcade.draw_circle_filled(h["x"] - ss * 0.5, h["y"] + ss * 0.3, ss * 0.6, c)
            arcade.draw_circle_filled(h["x"] + ss * 0.5, h["y"] + ss * 0.3, ss * 0.6, c)
            arcade.draw_triangle_filled(
                h["x"] - ss * 1.05, h["y"] + ss * 0.1,
                h["x"] + ss * 1.05, h["y"] + ss * 0.1,
                h["x"], h["y"] - ss * 1.1, c
            )

        # Надпись «Это ты»
        pulse = 1.0 + 0.05 * math.sin(self.t * 3)
        arcade.draw_text(
            "Это ты",
            SCREEN_WIDTH // 2 + 3,
            SCREEN_HEIGHT - 123,
            (20, 10, 30, 180),
            int(84 * pulse),
            anchor_x="center", anchor_y="center",
            font_name="Arial", bold=True
        )
        arcade.draw_text(
            "Это ты",
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT - 120,
            (255, 240, 250),
            int(84 * pulse),
            anchor_x="center", anchor_y="center",
            font_name="Arial", bold=True
        )
        glow = 0.5 + 0.5 * math.sin(self.t * 2)
        arcade.draw_text(
            "Это ты",
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT - 120,
            (255, 200, 230, int(40 + 40 * glow)),
            int(96 * pulse),
            anchor_x="center", anchor_y="center",
            font_name="Arial", bold=True
        )

        # Сердечко под надписью
        arcade.draw_text(
            "❤",
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT - 210,
            (255, 120, 160),
            int(64 * pulse),
            anchor_x="center", anchor_y="center",
            font_name="Arial", bold=True
        )

        # Кнопка «Назад»
        arcade.draw_lbwh_rectangle_filled(20, SCREEN_HEIGHT - 60, 130, 40, (60, 20, 80, 220))
        arcade.draw_lbwh_rectangle_outline(20, SCREEN_HEIGHT - 60, 130, 40, (255, 180, 220), 2)
        arcade.draw_text("← Назад", 85, SCREEN_HEIGHT - 40, (255, 220, 240), 16,
                         anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            if 20 <= x <= 150 and SCREEN_HEIGHT - 60 <= y <= SCREEN_HEIGHT - 20:
                self.window.show_view(self.window.winter)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.window.winter)


# ===================== ЭЛЕМЕНТЫ СЕРДЦА =====================

class LoveText:
    def __init__(self, x, y, size, color, phase, angle):
        self.x = x
        self.y = y
        self.size = size
        self.color = color
        self.phase = phase
        self.angle = angle
        self.text = "Я тебя люблю"
        self.alpha = 0
        self.appeared = False
        self.flash = 0.0

    def appear(self):
        self.appeared = True
        self.flash = 1.0

    def update(self, dt, t):
        if self.appeared:
            self.alpha = min(255, self.alpha + dt * 600)
        if self.flash > 0:
            self.flash = max(0, self.flash - dt * 2.5)

        k = 0.85 + 0.15 * math.sin(t * 2 + self.phase)
        r = min(255, int(self.color[0] * k + 120 * self.flash))
        g = min(255, int(self.color[1] * k + 120 * self.flash))
        b = min(255, int(self.color[2] * k + 120 * self.flash))
        self.display_color = (r, g, b, int(self.alpha))

    def draw(self, t, pulse):
        if self.alpha <= 0:
            return
        dx = math.sin(t * 1.5 + self.phase) * 1.5
        dy = math.cos(t * 1.2 + self.phase) * 1.5
        size = max(5, int(self.size * pulse))

        glow_alpha = int(self.alpha * 0.25)
        if glow_alpha > 5:
            arcade.draw_text(self.text, self.x + dx, self.y + dy,
                             (self.color[0], self.color[1], self.color[2], glow_alpha),
                             size + 4, anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)
        arcade.draw_text(self.text, self.x + dx, self.y + dy,
                         self.display_color, size,
                         anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)


class Spark:
    def __init__(self):
        cx = SCREEN_WIDTH // 2
        cy = SCREEN_HEIGHT // 2 - 20
        scale = min(SCREEN_WIDTH, SCREEN_HEIGHT) / 36
        ang = random.uniform(0, 2 * math.pi)
        r = scale * random.uniform(16, 20)
        self.x = cx + math.cos(ang) * r
        self.y = cy + math.sin(ang) * r
        self.vx = random.uniform(-0.3, 0.3)
        self.vy = random.uniform(-0.8, -0.2)
        self.size = random.uniform(2, 4)
        self.life = random.uniform(1.0, 2.5)
        self.max_life = self.life
        self.color = random.choice(PALETTE)

    def update(self, dt):
        self.x += self.vx * dt * 60
        self.y += self.vy * dt * 60
        self.life -= dt

    def draw(self):
        if self.life <= 0:
            return
        k = self.life / self.max_life
        arcade.draw_circle_filled(self.x, self.y, self.size * k,
                                  (self.color[0], self.color[1], self.color[2], int(255 * k)))


# ===================== ВИД: СЕРДЦЕ =====================

class LoveHeartView(arcade.View):
    def __init__(self):
        super().__init__()
        self.t = 0.0
        self.texts = []
        self.sparks = []
        self.next_index = 0
        self.spawn_timer = 0.0
        self._build_contour()

    def _build_contour(self):
        cx = SCREEN_WIDTH // 2
        cy = SCREEN_HEIGHT // 2 - 20
        scale = min(SCREEN_WIDTH, SCREEN_HEIGHT) / 36
        count = 140
        for i in range(count):
            t = 2 * math.pi * i / count
            hx, hy = heart_point(t)
            x = cx + hx * scale
            y = cy + hy * scale
            size = 16 + int(3 * math.sin(t * 3))
            color = random.choice(PALETTE)
            phase = random.uniform(0, 2 * math.pi)
            angle = random.uniform(-0.1, 0.1)
            self.texts.append(LoveText(x, y, size, color, phase, angle))

    def on_show_view(self):
        arcade.set_background_color((25, 6, 35))
        if getattr(self.window, "heart_sound", None) is not None:
            arcade.play_sound(self.window.heart_sound, volume=0.6)

    def on_draw(self):
        self.clear()
        pulse = 1 + 0.035 * math.sin(self.t * 3)
        for sp in self.sparks:
            sp.draw()
        for lt in self.texts:
            lt.draw(self.t, pulse)

        arcade.draw_lbwh_rectangle_filled(20, SCREEN_HEIGHT - 60, 130, 40, (60, 20, 80, 220))
        arcade.draw_lbwh_rectangle_outline(20, SCREEN_HEIGHT - 60, 130, 40, (255, 180, 220), 2)
        arcade.draw_text("← Назад", 85, SCREEN_HEIGHT - 40, (255, 220, 240), 16,
                         anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)

    def on_update(self, dt):
        self.t += dt
        if self.next_index < len(self.texts):
            self.spawn_timer += dt
            while self.spawn_timer >= 1.0 / APPEAR_SPEED and self.next_index < len(self.texts):
                self.spawn_timer -= 1.0 / APPEAR_SPEED
                lt = self.texts[self.next_index]
                lt.appear()
                for _ in range(3):
                    self.sparks.append(Spark())
                self.next_index += 1
        for lt in self.texts:
            lt.update(dt, self.t)
        for sp in self.sparks:
            sp.update(dt)
        self.sparks = [sp for sp in self.sparks if sp.life > 0]

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            if 20 <= x <= 150 and SCREEN_HEIGHT - 60 <= y <= SCREEN_HEIGHT - 20:
                self.window.show_view(self.window.winter)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.window.winter)


# ===================== МИНИ-ИГРА 1: ПОЙМАЙ СНЕЖИНКИ =====================

class CatchFlake:
    def __init__(self):
        self.x = random.uniform(40, SCREEN_WIDTH - 40)
        self.y = SCREEN_HEIGHT + random.uniform(0, 200)
        self.speed = random.uniform(120, 260)
        self.size = random.uniform(10, 18)
        self.color = random.choice([
            (255, 255, 255), (220, 240, 255), (255, 230, 245), (255, 240, 200),
            (200, 230, 255), (255, 220, 240)
        ])
        self.angle = random.uniform(0, 2 * math.pi)
        self.spin = random.uniform(-3, 3)
        self.glow = random.uniform(0, 2 * math.pi)
        self.caught = False

    def update(self, dt):
        self.y -= self.speed * dt
        self.angle += self.spin * dt
        self.glow += dt * 4

    def draw(self):
        r = self.size
        pulse = 0.7 + 0.3 * math.sin(self.glow)
        arcade.draw_circle_filled(self.x, self.y, r * 1.8 * pulse,
                                  (*self.color, int(40 * pulse)))
        for i in range(6):
            a = self.angle + i * math.pi / 3
            x2 = self.x + math.cos(a) * r
            y2 = self.y + math.sin(a) * r
            arcade.draw_line(self.x, self.y, x2, y2, self.color, 2)
            for k in (-0.6, 0.6):
                bx = self.x + math.cos(a) * r * 0.65
                by = self.y + math.sin(a) * r * 0.65
                arcade.draw_line(
                    bx, by,
                    bx + math.cos(a + k) * r * 0.35,
                    by + math.sin(a + k) * r * 0.35,
                    self.color, 2
                )
        arcade.draw_circle_filled(self.x, self.y, r * 0.2, (255, 255, 255, 220))


class Particle:
    def __init__(self, x, y, color=None):
        ang = random.uniform(0, 2 * math.pi)
        sp = random.uniform(60, 220)
        self.x = x
        self.y = y
        self.vx = math.cos(ang) * sp
        self.vy = math.sin(ang) * sp
        self.life = random.uniform(0.4, 0.9)
        self.max_life = self.life
        self.size = random.uniform(2, 5)
        self.color = color or random.choice([
            (255, 255, 255), (255, 230, 120), (255, 200, 230),
            (180, 230, 255), (255, 180, 120), (200, 255, 200)
        ])

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy -= 180 * dt
        self.life -= dt

    def draw(self):
        if self.life <= 0:
            return
        k = self.life / self.max_life
        arcade.draw_circle_filled(self.x, self.y, self.size * k,
                                  (*self.color, int(255 * k)))
        arcade.draw_circle_filled(self.x, self.y, self.size * k * 2,
                                  (*self.color, int(60 * k)))


# ===================== МИНИ-ИГРА 2: НАЙДИ ПАРЫ =====================

class MemoryCard:
    def __init__(self, cx, cy, symbol, color, card_w, card_h, delay=0.0):
        self.cx = cx
        self.cy = cy
        self.symbol = symbol
        self.color = color
        self.card_w = card_w
        self.card_h = card_h
        self.revealed = False
        self.matched = False
        self.flip = 0.0
        self.target_flip = 0.0
        self.flash = 0.0
        self.shake = 0.0
        self.delay = delay
        self.appear = 0.0

    def contains(self, x, y):
        return (abs(x - self.cx) < self.card_w / 2 and
                abs(y - self.cy) < self.card_h / 2)

    def reveal(self):
        self.revealed = True
        self.target_flip = 1.0

    def hide(self):
        self.revealed = False
        self.target_flip = 0.0

    def match(self):
        self.matched = True
        self.flash = 1.0

    def mismatch(self):
        self.shake = 1.0

    def update(self, dt):
        if self.delay > 0:
            self.delay -= dt
        else:
            self.appear = min(1.0, self.appear + dt * 4)

        speed = 6.0
        if self.flip < self.target_flip:
            self.flip = min(self.target_flip, self.flip + dt * speed)
        elif self.flip > self.target_flip:
            self.flip = max(self.target_flip, self.flip - dt * speed)

        if self.flash > 0:
            self.flash = max(0.0, self.flash - dt * 2.5)
        if self.shake > 0:
            self.shake = max(0.0, self.shake - dt * 3.0)

    def is_animating(self):
        return abs(self.flip - self.target_flip) > 0.01

    def draw(self, t):
        if self.appear <= 0:
            return

        scale = 0.6 + 0.4 * self.appear
        bounce = 1.0 + 0.12 * math.sin(self.flash * math.pi)
        scale *= bounce

        shake_dx = math.sin(t * 60) * 8 * self.shake

        w = self.card_w * scale
        h = self.card_h * scale
        cx = self.cx + shake_dx
        cy = self.cy

        if self.flip < 0.5:
            flip_w = max(0.05, 1.0 - self.flip * 2)
            draw_w = w * flip_w
            left = cx - draw_w / 2
            bottom = cy - h / 2
            arcade.draw_lbwh_rectangle_filled(left, bottom, draw_w, h, (70, 30, 100))
            arcade.draw_lbwh_rectangle_outline(left, bottom, draw_w, h, (255, 180, 220), 3)
            if flip_w > 0.3:
                pulse = 0.6 + 0.4 * math.sin(t * 4 + self.cx * 0.01)
                r = min(draw_w, h) * 0.28
                arcade.draw_circle_filled(cx, cy, r, (255, 200, 230, int(180 * pulse)))
                arcade.draw_circle_outline(cx, cy, r, (255, 240, 250, 200), 2)
        else:
            flip_w = max(0.05, (self.flip - 0.5) * 2)
            draw_w = w * flip_w
            left = cx - draw_w / 2
            bottom = cy - h / 2

            base = self.color if not self.matched else (150, 230, 170)
            if self.flash > 0:
                k = self.flash
                base = (
                    min(255, int(base[0] + 100 * k)),
                    min(255, int(base[1] + 100 * k)),
                    min(255, int(base[2] + 100 * k)),
                )
            arcade.draw_lbwh_rectangle_filled(left, bottom, draw_w, h, base)
            arcade.draw_lbwh_rectangle_outline(left, bottom, draw_w, h, arcade.color.WHITE, 3)

            if self.matched:
                arcade.draw_lbwh_rectangle_outline(
                    left - 4, bottom - 4, draw_w + 8, h + 8,
                    (255, 250, 180, 120), 3
                )

            if flip_w > 0.5:
                self._draw_symbol(cx, cy, scale)

    def _draw_symbol(self, cx, cy, scale):
        s = 28 * scale
        sym = self.symbol
        white = arcade.color.WHITE
        black = arcade.color.BLACK

        if sym == "circle":
            arcade.draw_circle_filled(cx, cy, s, white)
            arcade.draw_circle_outline(cx, cy, s, black, 2)
        elif sym == "square":
            arcade.draw_lbwh_rectangle_filled(cx - s, cy - s, s * 2, s * 2, white)
            arcade.draw_lbwh_rectangle_outline(cx - s, cy - s, s * 2, s * 2, black, 2)
        elif sym == "triangle":
            arcade.draw_triangle_filled(cx, cy + s, cx - s, cy - s, cx + s, cy - s, white)
            arcade.draw_triangle_outline(cx, cy + s, cx - s, cy - s, cx + s, cy - s, black, 2)
        elif sym == "diamond":
            pts = [(cx, cy + s), (cx + s, cy), (cx, cy - s), (cx - s, cy)]
            arcade.draw_polygon_filled(pts, white)
            arcade.draw_polygon_outline(pts, black, 2)
        elif sym == "star":
            pts = []
            for i in range(10):
                ang = -math.pi / 2 + i * math.pi / 5
                rad = s if i % 2 == 0 else s * 0.45
                pts.append((cx + math.cos(ang) * rad, cy + math.sin(ang) * rad))
            arcade.draw_polygon_filled(pts, white)
            arcade.draw_polygon_outline(pts, black, 2)
        elif sym == "heart":
            r = s * 0.55
            arcade.draw_circle_filled(cx - r * 0.55, cy + r * 0.25, r, white)
            arcade.draw_circle_filled(cx + r * 0.55, cy + r * 0.25, r, white)
            arcade.draw_triangle_filled(
                cx - r * 1.1, cy + r * 0.1,
                cx + r * 1.1, cy + r * 0.1,
                cx, cy - r * 1.15,
                white
            )
            arcade.draw_circle_outline(cx - r * 0.55, cy + r * 0.25, r, black, 2)
            arcade.draw_circle_outline(cx + r * 0.55, cy + r * 0.25, r, black, 2)


class MemoryView(arcade.View):
    def __init__(self):
        super().__init__()
        self.t = 0.0
        self.cards = []
        self.first = None
        self.second = None
        self.lock = False
        self.lock_timer = 0.0
        self.wait_close = False
        self.win = False
        self.win_timer = 0.0
        self._build_cards()

    def _build_cards(self):
        symbols = ["circle", "square", "triangle", "diamond", "star", "heart"]
        pairs = symbols * 2
        random.shuffle(pairs)

        cols = 4
        rows = 3
        card_w = 110
        card_h = 110
        gap = 25

        total_w = cols * card_w + (cols - 1) * gap
        total_h = rows * card_h + (rows - 1) * gap

        start_x = (SCREEN_WIDTH - total_w) / 2 + card_w / 2
        start_y = (SCREEN_HEIGHT + total_h) / 2 - card_h / 2 - 120

        colors = [
            (255, 120, 160), (255, 180, 120), (140, 200, 255),
            (180, 140, 255), (120, 220, 180), (255, 150, 200)
        ]
        color_map = {s: colors[i % len(colors)] for i, s in enumerate(symbols)}

        for idx, sym in enumerate(pairs):
            row = idx // cols
            col = idx % cols
            cx = start_x + col * (card_w + gap)
            cy = start_y - row * (card_h + gap)
            delay = idx * 0.04
            self.cards.append(MemoryCard(cx, cy, sym, color_map[sym], card_w, card_h, delay))

    def on_show_view(self):
        arcade.set_background_color((30, 20, 60))

    def on_update(self, dt):
        self.t += dt

        for c in self.cards:
            c.update(dt)

        if self.lock:
            self.lock_timer += dt
            if self.lock_timer >= 1.2:
                if self.first and self.second:
                    if self.first.symbol == self.second.symbol:
                        self.first.match()
                        self.second.match()
                    else:
                        self.first.mismatch()
                        self.second.mismatch()
                        self.first.hide()
                        self.second.hide()
                self.first = None
                self.second = None
                self.lock_timer = 0.0
                self.wait_close = True

        if self.wait_close:
            if all(not c.is_animating() for c in self.cards if not c.matched):
                self.lock = False
                self.wait_close = False

        if all(c.matched for c in self.cards):
            if not self.win:
                self.win = True
                self.win_timer = 0.0
            else:
                self.win_timer += dt

    def on_draw(self):
        self.clear()

        for i in range(20):
            c = (30 + i, 20 + i, 60 + i)
            arcade.draw_lbwh_rectangle_filled(0, i * SCREEN_HEIGHT / 20,
                                              SCREEN_WIDTH, SCREEN_HEIGHT / 20 + 1, c)

        for i in range(6):
            ang = self.t * 0.3 + i * math.pi / 3
            px = SCREEN_WIDTH // 2 + math.cos(ang) * 380
            py = SCREEN_HEIGHT // 2 + math.sin(ang) * 220
            arcade.draw_circle_filled(px, py, 120, (90, 50, 140, 30))

        for card in self.cards:
            card.draw(self.t)

        arcade.draw_text("Найди пары!", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 45,
                         (255, 230, 245), 30, anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)

        arcade.draw_lbwh_rectangle_filled(20, SCREEN_HEIGHT - 100, 130, 40, (60, 20, 80, 220))
        arcade.draw_lbwh_rectangle_outline(20, SCREEN_HEIGHT - 100, 130, 40, (255, 180, 220), 2)
        arcade.draw_text("← Назад", 85, SCREEN_HEIGHT - 80, (255, 220, 240), 16,
                         anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)

        if self.win:
            alpha = min(170, int(self.win_timer * 400))
            arcade.draw_lbwh_rectangle_filled(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT, (0, 0, 0, alpha))
            text_alpha = min(255, int(self.win_timer * 400))
            arcade.draw_text("Ты нашла все пары!", SCREEN_WIDTH // 2,
                             SCREEN_HEIGHT // 2 + 70, (255, 230, 245, text_alpha), 40,
                             anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)
            arcade.draw_text("У тебя потрясающая память!", SCREEN_WIDTH // 2,
                             SCREEN_HEIGHT // 2,
                             (255, 210, 230, text_alpha), 28, anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)
            arcade.draw_text("Ты запоминаешь всё самое важное", SCREEN_WIDTH // 2,
                             SCREEN_HEIGHT // 2 - 50, (255, 240, 250, text_alpha), 22,
                             anchor_x="center", anchor_y="center")
            arcade.draw_text("Нажми R, чтобы сыграть снова, или ESC — назад",
                             SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 120,
                             (255, 200, 230, text_alpha), 16, anchor_x="center", anchor_y="center")

    def on_mouse_press(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT:
            return

        if 20 <= x <= 150 and SCREEN_HEIGHT - 100 <= y <= SCREEN_HEIGHT - 60:
            self.window.show_view(self.window.winter)
            return

        if self.lock or self.win or self.wait_close:
            return

        for card in self.cards:
            if (not card.revealed and not card.matched and
                    not card.is_animating() and card.contains(x, y)):
                card.reveal()
                if self.first is None:
                    self.first = card
                elif self.second is None:
                    self.second = card
                    self.lock = True
                    self.lock_timer = 0.0
                break

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.window.winter)
        if key == arcade.key.R and self.win:
            self.cards = []
            self.first = None
            self.second = None
            self.lock = False
            self.wait_close = False
            self.win = False
            self.win_timer = 0.0
            self._build_cards()


# ===================== МИНИ-ИГРА 3: ЛОВКИЙ КЛИК =====================
CANVAS_X1 = 40
CANVAS_Y1 = 90
CANVAS_X2 = SCREEN_WIDTH - 40
CANVAS_Y2 = SCREEN_HEIGHT - 70

CELL = 40
COLS = (CANVAS_X2 - CANVAS_X1) // CELL
ROWS = (CANVAS_Y2 - CANVAS_Y1) // CELL

PHASE_SHOW = "show"
PHASE_INPUT = "input"
PHASE_CHECK = "check"
PHASE_WIN = "win"
PHASE_LOSE = "lose"


def _make_levels():
    def shape(points):
        return [(c, r) for c, r in points]

    return [
        # 1 — сердечко
        {
            "name": "Сердечко",
            "cells": shape([
                (10, 12), (11, 13), (12, 12), (13, 13), (14, 12),
                (9, 11), (11, 11), (13, 11), (15, 11),
                (9, 10), (10, 10), (11, 10), (12, 10), (13, 10), (14, 10), (15, 10),
                (10, 9), (11, 9), (12, 9), (13, 9), (14, 9),
                (11, 8), (12, 8), (13, 8),
                (12, 7),
            ]),
        },
        # 2 — ёлочка
        {
            "name": "Ёлочка",
            "cells": shape([
                (12, 7),
                (11, 8), (12, 8), (13, 8),
                (10, 9), (11, 9), (12, 9), (13, 9), (14, 9),
                (11, 10), (12, 10), (13, 10),
                (9, 11), (10, 11), (11, 11), (12, 11), (13, 11), (14, 11), (15, 11),
                (10, 12), (11, 12), (12, 12), (13, 12), (14, 12),
                (12, 6), (12, 5),
            ]),
        },
        # 3 — звёздочка
        {
            "name": "Звёздочка",
            "cells": shape([
                (12, 13),
                (12, 12),
                (9, 11), (10, 11), (12, 11), (14, 11), (15, 11),
                (10, 10), (11, 10), (12, 10), (13, 10), (14, 10),
                (11, 9), (12, 9), (13, 9),
                (10, 8), (14, 8),
                (9, 7), (15, 7),
            ]),
        },
        # 4 — домик
        {
            "name": "Домик",
            "cells": shape([
                (12, 13),
                (11, 12), (12, 12), (13, 12),
                (10, 11), (11, 11), (12, 11), (13, 11), (14, 11),
                (9, 10), (10, 10), (11, 10), (13, 10), (14, 10), (15, 10),
                (9, 9), (10, 9), (11, 9), (13, 9), (14, 9), (15, 9),
                (9, 8), (10, 8), (11, 8), (13, 8), (14, 8), (15, 8),
                (9, 7), (10, 7), (11, 7), (13, 7), (14, 7), (15, 7),
            ]),
        },
        # 5 — рыбка
        {
            "name": "Рыбка",
            "cells": shape([
                (9, 10), (10, 10), (11, 10), (12, 10), (13, 10), (14, 10),
                (9, 9), (12, 9), (13, 9), (14, 9),
                (9, 8), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8),
                (12, 11), (13, 11),
                (12, 7), (13, 7),
                (8, 11), (8, 7),
            ]),
        },
    ]


class Snowflake2:
    def __init__(self):
        self.x = random.uniform(0, SCREEN_WIDTH)
        self.y = random.uniform(0, SCREEN_HEIGHT)
        self.size = random.uniform(2, 4)
        self.speed = random.uniform(30, 70)
        self.drift = random.uniform(-10, 10)
        self.phase = random.uniform(0, math.tau)

    def update(self, dt):
        self.y -= self.speed * dt
        self.phase += dt * 2
        self.x += (self.drift + math.sin(self.phase) * 8) * dt
        if self.y < -10:
            self.y = SCREEN_HEIGHT + 10
            self.x = random.uniform(0, SCREEN_WIDTH)

    def draw(self):
        arcade.draw_circle_filled(self.x, self.y, self.size, (255, 255, 255, 180))


class DrawRepeatGame(arcade.View):
    def __init__(self):
        super().__init__()
        arcade.set_background_color((20, 30, 60))
        self.levels = _make_levels()
        self.level_idx = 0
        self.lives = 3
        self.score = 0
        self.phase = PHASE_SHOW
        self.phase_timer = 0.0
        self.show_index = 0
        self.show_timer = 0.0
        self.user_cells = set()
        self.message = ""
        self.message_t = 0.0
        self.result_percent = 0
        self.t = 0.0
        self.snowflakes = [Snowflake2() for _ in range(70)]
        self.mouse_x = 0
        self.mouse_y = 0

    def _level(self):
        return self.levels[self.level_idx]

    def _cell_at(self, x, y):
        if not (CANVAS_X1 <= x <= CANVAS_X2 and CANVAS_Y1 <= y <= CANVAS_Y2):
            return None
        c = int((x - CANVAS_X1) // CELL)
        r = int((y - CANVAS_Y1) // CELL)
        if 0 <= c < COLS and 0 <= r < ROWS:
            return c, r
        return None

    def reset_level(self):
        self.phase = PHASE_SHOW
        self.phase_timer = 0.0
        self.show_index = 0
        self.show_timer = 0.0
        self.user_cells = set()
        self.result_percent = 0
        self.message = f"Уровень {self.level_idx + 1}: {self._level()['name']} — смотри, какие клетки закрашивает бот"
        self.message_t = 2.0

    def reset_game(self):
        self.level_idx = 0
        self.lives = 3
        self.score = 0
        self.reset_level()

    def _check_similarity(self):
        target = set(self._level()["cells"])
        if not target:
            return 0
        matched = target & self.user_cells
        return int(len(matched) / len(target) * 100)

    def on_update(self, dt):
        self.t += dt
        if self.message_t > 0:
            self.message_t -= dt
        for f in self.snowflakes:
            f.update(dt)

        if self.phase == PHASE_SHOW:
            self.show_timer += dt
            if self.show_index < len(self._level()["cells"]):
                if self.show_timer >= 0.35:
                    self.show_timer = 0.0
                    self.show_index += 1
            else:
                self.phase_timer += dt
                if self.phase_timer > 1.0:
                    self.phase = PHASE_INPUT
                    self.user_cells = set()
                    self.message = "Твой ход — закрась те же клетки. Пробел — проверить"
                    self.message_t = 2.5

        elif self.phase == PHASE_CHECK:
            self.phase_timer += dt
            if self.phase_timer > 1.2:
                if self.result_percent >= 80:
                    self.score += 50 + self.level_idx * 20
                    if self.level_idx + 1 >= len(self.levels):
                        self.phase = PHASE_WIN
                        self.message = "Победа! Ты прошёл все 5 уровней!"
                    else:
                        self.level_idx += 1
                        self.reset_level()
                else:
                    self.lives -= 1
                    if self.lives <= 0:
                        self.phase = PHASE_LOSE
                        self.message = "Игра окончена"
                    else:
                        self.phase = PHASE_SHOW
                        self.phase_timer = 0.0
                        self.show_index = 0
                        self.show_timer = 0.0
                        self.user_cells = set()
                        self.result_percent = 0
                        self.message = f"Схожесть {self.result_percent}% < 80%. Попробуй ещё!"
                        self.message_t = 2.0

    def on_draw(self):
        self.clear()

        for i in range(30):
            t = i / 30
            r = int(15 + 25 * t)
            g = int(25 + 40 * t)
            b = int(55 + 80 * t)
            arcade.draw_lbwh_rectangle_filled(
                0, i * SCREEN_HEIGHT / 30,
                SCREEN_WIDTH, SCREEN_HEIGHT / 30 + 1,
                (r, g, b)
            )

        for f in self.snowflakes:
            f.draw()

        arcade.draw_lrbt_rectangle_filled(CANVAS_X1, CANVAS_X2, CANVAS_Y1, CANVAS_Y2,
                                          (250, 248, 240))
        arcade.draw_lrbt_rectangle_outline(CANVAS_X1, CANVAS_X2, CANVAS_Y1, CANVAS_Y2,
                                           (255, 215, 150), 3)

        for c in range(COLS + 1):
            x = CANVAS_X1 + c * CELL
            arcade.draw_line(x, CANVAS_Y1, x, CANVAS_Y2, (210, 210, 220), 1)
        for r in range(ROWS + 1):
            y = CANVAS_Y1 + r * CELL
            arcade.draw_line(CANVAS_X1, y, CANVAS_X2, y, (210, 210, 220), 1)
        for c in range(0, COLS + 1, 4):
            x = CANVAS_X1 + c * CELL
            arcade.draw_line(x, CANVAS_Y1, x, CANVAS_Y2, (170, 170, 190), 1)
        for r in range(0, ROWS + 1, 4):
            y = CANVAS_Y1 + r * CELL
            arcade.draw_line(CANVAS_X1, y, CANVAS_X2, y, (170, 170, 190), 1)

        if self.phase in (PHASE_SHOW, PHASE_CHECK):
            for i, (c, r) in enumerate(self._level()["cells"][:self.show_index]):
                x = CANVAS_X1 + c * CELL
                y = CANVAS_Y1 + r * CELL
                arcade.draw_lrbt_rectangle_filled(x + 2, x + CELL - 2,
                                                  y + 2, y + CELL - 2,
                                                  (60, 60, 60))
        if self.phase == PHASE_CHECK:
            for (c, r) in self._level()["cells"]:
                x = CANVAS_X1 + c * CELL
                y = CANVAS_Y1 + r * CELL
                arcade.draw_lrbt_rectangle_outline(x + 2, x + CELL - 2,
                                                   y + 2, y + CELL - 2,
                                                   (60, 60, 60), 2)

        for (c, r) in self.user_cells:
            x = CANVAS_X1 + c * CELL
            y = CANVAS_Y1 + r * CELL
            arcade.draw_lrbt_rectangle_filled(x + 4, x + CELL - 4,
                                              y + 4, y + CELL - 4,
                                              (60, 120, 200, 220))

        cell = self._cell_at(self.mouse_x, self.mouse_y)
        if cell is not None:
            c, r = cell
            x = CANVAS_X1 + c * CELL
            y = CANVAS_Y1 + r * CELL
            arcade.draw_lrbt_rectangle_outline(x, x + CELL, y, y + CELL,
                                               (255, 200, 80), 2)

        arcade.draw_text(f"Уровень {self.level_idx + 1}/5 — {self._level()['name']}",
                         SCREEN_WIDTH // 2, SCREEN_HEIGHT - 35,
                         (255, 240, 200), 26, anchor_x="center",
                         font_name="Arial", bold=True)
        arcade.draw_text(f"Очки: {self.score}   Жизни: {self.lives}",
                         SCREEN_WIDTH // 2, SCREEN_HEIGHT - 66,
                         (255, 220, 160), 18, anchor_x="center",
                         font_name="Arial")

        if self.result_percent > 0:
            color = (120, 240, 140) if self.result_percent >= 80 else (255, 120, 120)
            arcade.draw_text(f"Схожесть: {self.result_percent}%",
                             SCREEN_WIDTH // 2, CANVAS_Y1 - 30,
                             color, 24, anchor_x="center",
                             font_name="Arial", bold=True)

        if self.message_t > 0:
            a = int(255 * min(1.0, self.message_t))
            arcade.draw_text(self.message, SCREEN_WIDTH // 2, 50,
                             (255, 240, 200, a), 18,
                             anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)

        arcade.draw_text("ЛКМ — закрасить клетку, Пробел — проверить, R — рестарт, ESC — выход",
                         SCREEN_WIDTH // 2, 20, (255, 255, 255, 160), 12,
                         anchor_x="center", anchor_y="center",
                         font_name="Arial")

        if self.phase == PHASE_WIN:
            arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT, (0, 0, 0, 160))
            arcade.draw_text("ПОБЕДА!", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40,
                             (255, 240, 200), 52, anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)
            arcade.draw_text(f"Очки: {self.score}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20,
                             (255, 240, 250), 28, anchor_x="center", anchor_y="center")
            arcade.draw_text("Нажми R для рестарта", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80,
                             (255, 240, 250, 220), 18, anchor_x="center", anchor_y="center")

        if self.phase == PHASE_LOSE:
            arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT, (0, 0, 0, 160))
            arcade.draw_text("Игра окончена", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40,
                             (255, 200, 200), 48, anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)
            arcade.draw_text(f"Очки: {self.score}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20,
                             (255, 240, 250), 28, anchor_x="center", anchor_y="center")
            arcade.draw_text("Нажми R для рестарта", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80,
                             (255, 240, 250, 220), 18, anchor_x="center", anchor_y="center")

    def on_mouse_motion(self, x, y, dx, dy):
        self.mouse_x = x
        self.mouse_y = y

    def on_mouse_press(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT or self.phase != PHASE_INPUT:
            return
        cell = self._cell_at(x, y)
        if cell is None:
            return
        if cell in self.user_cells:
            self.user_cells.remove(cell)
        else:
            self.user_cells.add(cell)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(NewYearView())
        elif key == arcade.key.R:
            self.reset_game()
        elif key == arcade.key.SPACE and self.phase == PHASE_INPUT:
            self.result_percent = self._check_similarity()
            self.phase = PHASE_CHECK
            self.phase_timer = 0.0
            if self.result_percent >= 80:
                self.message = f"Отлично! {self.result_percent}% — уровень пройден"
            else:
                self.message = f"Схожесть {self.result_percent}% — недостаточно"
            self.message_t = 2.0


# ===================== МИНИ-ИГРА 4: НАРЯДИ СНЕГУРОЧКУ =====================

class SnowMaiden:
    def __init__(self, cx, cy, scale=1.0):
        self.cx = cx
        self.cy = cy
        self.scale = scale
        self.t = 0.0

        self.hairstyle = 0
        self.dress = 0
        self.accessory = 0
        self.pattern = 0
        self.cape = 0
        self.belt = 0

        self.appear = 0.0
        self.sparkles = []
        self.floating_flakes = []

        self.sel_hairstyle = 0.0
        self.sel_dress = 0.0
        self.sel_accessory = 0.0
        self.sel_pattern = 0.0
        self.sel_cape = 0.0
        self.sel_belt = 0.0

        self._init_flakes()

    def _init_flakes(self):
        for _ in range(14):
            self.floating_flakes.append({
                "ang": random.uniform(0, 2 * math.pi),
                "r": random.uniform(140, 230),
                "speed": random.uniform(0.4, 1.2),
                "size": random.uniform(2, 5),
                "phase": random.uniform(0, 2 * math.pi),
            })

    def set_hairstyle(self, idx):
        if self.hairstyle != idx:
            self.hairstyle = idx
            self.sel_hairstyle = 1.0
            self._spawn_sparkles(self.cx, self.cy + 260 * self.scale)

    def set_dress(self, idx):
        if self.dress != idx:
            self.dress = idx
            self.sel_dress = 1.0
            self._spawn_sparkles(self.cx, self.cy + 40 * self.scale)

    def set_accessory(self, idx):
        if self.accessory != idx:
            self.accessory = idx
            self.sel_accessory = 1.0
            self._spawn_sparkles(self.cx, self.cy + 360 * self.scale)

    def set_pattern(self, idx):
        if self.pattern != idx:
            self.pattern = idx
            self.sel_pattern = 1.0
            self._spawn_sparkles(self.cx, self.cy - 30 * self.scale)

    def set_cape(self, idx):
        if self.cape != idx:
            self.cape = idx
            self.sel_cape = 1.0
            self._spawn_sparkles(self.cx, self.cy + 120 * self.scale)

    def set_belt(self, idx):
        if self.belt != idx:
            self.belt = idx
            self.sel_belt = 1.0
            self._spawn_sparkles(self.cx, self.cy - 100 * self.scale)

    def _spawn_sparkles(self, x, y):
        for _ in range(20):
            ang = random.uniform(0, 2 * math.pi)
            sp = random.uniform(40, 140)
            self.sparkles.append({
                "x": x,
                "y": y,
                "vx": math.cos(ang) * sp,
                "vy": math.sin(ang) * sp + 60,
                "life": random.uniform(0.5, 1.1),
                "max_life": 1.1,
                "size": random.uniform(2, 6),
                "color": random.choice([
                    (255, 255, 255), (255, 230, 120),
                    (255, 200, 230), (180, 230, 255),
                    (255, 180, 120)
                ])
            })

    def update(self, dt):
        self.t += dt
        self.appear = min(1.0, self.appear + dt * 4)

        for attr in ("sel_hairstyle", "sel_dress", "sel_accessory",
                     "sel_pattern", "sel_cape", "sel_belt"):
            v = getattr(self, attr)
            if v > 0:
                setattr(self, attr, max(0.0, v - dt * 2.5))

        for sp in self.sparkles:
            sp["x"] += sp["vx"] * dt
            sp["y"] += sp["vy"] * dt
            sp["vy"] -= 120 * dt
            sp["life"] -= dt
        self.sparkles = [sp for sp in self.sparkles if sp["life"] > 0]

        for f in self.floating_flakes:
            f["ang"] += f["speed"] * dt

    def _draw_flake(self, x, y, r, color, alpha=255):
        for i in range(6):
            a = i * math.pi / 3 + self.t
            arcade.draw_line(
                x, y,
                x + math.cos(a) * r, y + math.sin(a) * r,
                (*color, alpha), 2
            )
            bx = x + math.cos(a) * r * 0.6
            by = y + math.sin(a) * r * 0.6
            for k in (-0.7, 0.7):
                arcade.draw_line(
                    bx, by,
                    bx + math.cos(a + k) * r * 0.35,
                    by + math.sin(a + k) * r * 0.35,
                    (*color, alpha), 2
                )

    def draw(self):
        if self.appear <= 0:
            return

        breathe = 1.0 + 0.015 * math.sin(self.t * 2.2)
        sway = math.sin(self.t * 1.6) * 4
        s = self.scale * (0.9 + 0.1 * self.appear) * breathe
        x = self.cx + sway
        y = self.cy + math.sin(self.t * 1.8) * 3

        for f in self.floating_flakes:
            fx = x + math.cos(f["ang"]) * f["r"] * s
            fy = y + 20 * s + math.sin(f["ang"]) * f["r"] * 0.6 * s
            pulse = 0.7 + 0.3 * math.sin(self.t * 3 + f["phase"])
            self._draw_flake(fx, fy, f["size"] * s * pulse,
                             (255, 255, 255), int(140 * pulse))

        arcade.draw_ellipse_filled(x, y - 235 * s, 210 * s, 40 * s, (0, 0, 0, 60))

        dress_colors = [
            (150, 210, 255),
            (220, 80, 110),
            (245, 245, 255),
            (190, 160, 255),
            (120, 230, 200),
        ]
        dress_color = dress_colors[self.dress % len(dress_colors)]

        if self.cape > 0:
            cape_colors = {
                1: (255, 255, 255, 210),
                2: (245, 235, 255, 230),
                3: (255, 220, 235, 220),
            }
            cc = cape_colors[self.cape]
            wave = math.sin(self.t * 2.5) * 6
            arcade.draw_triangle_filled(
                x - 130 * s, y - 190 * s,
                x, y + 50 * s,
                x - 20 * s + wave, y - 190 * s,
                cc
            )
            arcade.draw_triangle_filled(
                x + 130 * s, y - 190 * s,
                x, y + 50 * s,
                x + 20 * s - wave, y - 190 * s,
                cc
            )

        arcade.draw_triangle_filled(
            x - 100 * s, y - 200 * s,
            x + 100 * s, y - 200 * s,
            x, y + 55 * s,
            dress_color
        )
        arcade.draw_triangle_filled(
            x - 55 * s, y - 50 * s,
            x + 55 * s, y - 50 * s,
            x, y + 55 * s,
            tuple(min(255, c + 30) for c in dress_color)
        )

        shine = (math.sin(self.t * 2) + 1) / 2
        arcade.draw_circle_filled(
            x - 42 * s, y - 120 * s, 26 * s * (0.6 + 0.4 * shine),
            (255, 255, 255, int(40 + 40 * shine))
        )

        if self.pattern == 1:
            for py in (-160, -105, -50):
                for px in (-50, 0, 50):
                    if abs(px) < (200 + py) * 0.5:
                        sx = x + px * s
                        sy = y + py * s
                        for i in range(6):
                            a = i * math.pi / 3 + self.t
                            arcade.draw_line(
                                sx, sy,
                                sx + math.cos(a) * 12 * s,
                                sy + math.sin(a) * 12 * s,
                                (255, 255, 255, 220), 2
                            )
        elif self.pattern == 2:
            for py in (-185, -140, -95, -50):
                width = (200 + py) * 0.5
                arcade.draw_lbwh_rectangle_filled(
                    x - width * s, y + py * s, width * 2 * s, 7 * s,
                    (255, 255, 255, 180)
                )
        elif self.pattern == 3:
            for py in (-150, -95, -40):
                for px in (-45, 0, 45):
                    hx = x + px * s
                    hy = y + py * s
                    r = 8 * s
                    arcade.draw_circle_filled(hx - r * 0.5, hy + r * 0.3, r * 0.6, (255, 255, 255, 220))
                    arcade.draw_circle_filled(hx + r * 0.5, hy + r * 0.3, r * 0.6, (255, 255, 255, 220))
                    arcade.draw_triangle_filled(
                        hx - r * 1.05, hy + r * 0.1,
                        hx + r * 1.05, hy + r * 0.1,
                        hx, hy - r * 1.1, (255, 255, 255, 220)
                    )

        arcade.draw_lbwh_rectangle_filled(
            x - 103 * s, y - 208 * s, 206 * s, 15 * s, arcade.color.WHITE
        )

        arm_wave = math.sin(self.t * 2.5) * 4
        arcade.draw_line(x - 50 * s, y + 25 * s, x - 110 * s, y - 45 * s + arm_wave,
                         dress_color, max(2, int(24 * s)))
        arcade.draw_line(x + 50 * s, y + 25 * s, x + 110 * s, y - 45 * s - arm_wave,
                         dress_color, max(2, int(24 * s)))
        arcade.draw_circle_filled(x - 112 * s, y - 50 * s + arm_wave, 15 * s, arcade.color.WHITE)
        arcade.draw_circle_filled(x + 112 * s, y - 50 * s - arm_wave, 15 * s, arcade.color.WHITE)

        if self.belt == 1:
            bc = (255, 255, 255)
        elif self.belt == 2:
            bc = (255, 215, 80)
        elif self.belt == 3:
            bc = (255, 150, 200)
        else:
            bc = None
        if bc:
            k = 1.0 + 0.2 * self.sel_belt
            arcade.draw_line(x - 58 * s, y - 55 * s, x + 58 * s, y - 55 * s,
                             bc, max(2, int(11 * s * k)))
            arcade.draw_circle_filled(x, y - 55 * s, 9 * s * k, bc)
            if self.sel_belt > 0:
                arcade.draw_circle_outline(x, y - 55 * s, 18 * s * (1 + self.sel_belt),
                                           (255, 255, 255, int(180 * self.sel_belt)), 2)

        head_y = y + 115 * s
        head_r = 58 * s

        arcade.draw_ellipse_filled(x, head_y - head_r * 0.95, head_r * 1.7, head_r * 0.35,
                                   (220, 180, 170, 70))

        arcade.draw_circle_filled(x, head_y, head_r, (255, 228, 205))
        arcade.draw_circle_filled(x - head_r * 0.35, head_y + head_r * 0.35, head_r * 0.35,
                                  (255, 240, 225, 140))

        arcade.draw_circle_filled(x - head_r * 0.62, head_y - head_r * 0.15,
                                  head_r * 0.22, (255, 165, 175, 150))
        arcade.draw_circle_filled(x + head_r * 0.62, head_y - head_r * 0.15,
                                  head_r * 0.22, (255, 165, 175, 150))

        arcade.draw_arc_outline(x - head_r * 0.38, head_y + head_r * 0.38,
                                head_r * 0.34, head_r * 0.16,
                                (200, 160, 150), 20, 160, max(2, int(3 * s)))
        arcade.draw_arc_outline(x + head_r * 0.38, head_y + head_r * 0.38,
                                head_r * 0.34, head_r * 0.16,
                                (200, 160, 150), 20, 160, max(2, int(3 * s)))

        blink = 1.0
        if math.sin(self.t * 1.2) > 0.97:
            blink = 0.15
        eye_w = head_r * 0.26
        eye_h = head_r * 0.30 * blink
        eye_y = head_y + head_r * 0.05

        arcade.draw_ellipse_filled(x - head_r * 0.36, eye_y, eye_w * 1.15, eye_h * 1.15,
                                   (255, 255, 255))
        arcade.draw_ellipse_filled(x + head_r * 0.36, eye_y, eye_w * 1.15, eye_h * 1.15,
                                   (255, 255, 255))
        if blink > 0.5:
            arcade.draw_circle_filled(x - head_r * 0.36, eye_y, eye_w * 0.62, (80, 120, 170))
            arcade.draw_circle_filled(x + head_r * 0.36, eye_y, eye_w * 0.62, (80, 120, 170))
            arcade.draw_circle_filled(x - head_r * 0.36, eye_y, eye_w * 0.32, (30, 20, 40))
            arcade.draw_circle_filled(x + head_r * 0.36, eye_y, eye_w * 0.32, (30, 20, 40))
            arcade.draw_circle_filled(x - head_r * 0.40, eye_y + eye_w * 0.22,
                                      eye_w * 0.16, arcade.color.WHITE)
            arcade.draw_circle_filled(x + head_r * 0.32, eye_y + eye_w * 0.22,
                                      eye_w * 0.16, arcade.color.WHITE)
        arcade.draw_arc_outline(x - head_r * 0.36, eye_y + eye_h * 0.6,
                                eye_w * 1.15, eye_h * 0.9,
                                (90, 60, 70), 0, 180, max(1, int(2 * s)))
        arcade.draw_arc_outline(x + head_r * 0.36, eye_y + eye_h * 0.6,
                                eye_w * 1.15, eye_h * 0.9,
                                (90, 60, 70), 0, 180, max(1, int(2 * s)))

        arcade.draw_arc_outline(x, head_y - head_r * 0.18,
                                head_r * 0.14, head_r * 0.12,
                                (210, 150, 140), 200, 340, max(2, int(2 * s)))

        arcade.draw_arc_outline(x, head_y - head_r * 0.22,
                                head_r * 0.55, head_r * 0.38,
                                (200, 70, 90), 200, 340, max(2, int(4 * s)))
        arcade.draw_arc_outline(x, head_y - head_r * 0.26,
                                head_r * 0.25, head_r * 0.12,
                                (255, 180, 190), 210, 330, max(1, int(2 * s)))

        hair_color = (250, 245, 255)
        if self.hairstyle == 0:
            arcade.draw_circle_filled(x, head_y + 35 * s, 64 * s, hair_color)
            for i in range(4):
                sway_h = math.sin(self.t * 3 + i) * 3
                arcade.draw_circle_filled(
                    x - 62 * s + sway_h, head_y - 12 * s - i * 32 * s,
                    21 * s - i * 2 * s, hair_color
                )
        elif self.hairstyle == 1:
            arcade.draw_circle_filled(x, head_y + 35 * s, 66 * s, hair_color)
            wave = math.sin(self.t * 2.5) * 5
            arcade.draw_ellipse_filled(x - 62 * s + wave, head_y - 45 * s, 44 * s, 110 * s, hair_color)
            arcade.draw_ellipse_filled(x + 62 * s - wave, head_y - 45 * s, 44 * s, 110 * s, hair_color)
            for dx in (-85, -50, 50, 85):
                arcade.draw_circle_filled(x + dx * s + wave * 0.5, head_y - 100 * s, 17 * s, hair_color)
        elif self.hairstyle == 2:
            arcade.draw_circle_filled(x, head_y + 35 * s, 64 * s, hair_color)
            arcade.draw_circle_filled(x, head_y + 102 * s, 38 * s, hair_color)
            arcade.draw_circle_outline(x, head_y + 102 * s, 38 * s, (220, 200, 240), 3)
        else:
            arcade.draw_circle_filled(x, head_y + 35 * s, 64 * s, hair_color)
            wave = math.sin(self.t * 3) * 6
            arcade.draw_ellipse_filled(x + 76 * s + wave, head_y - 55 * s, 40 * s, 140 * s, hair_color)
            arcade.draw_circle_filled(x + 96 * s + wave, head_y - 130 * s, 21 * s, hair_color)

        if self.accessory == 1:
            pts = []
            for i in range(7):
                ang = math.pi + i * math.pi / 6
                rad = 82 * s if i % 2 == 0 else 65 * s
                pts.append((x + math.cos(ang) * rad,
                            head_y + 46 * s + math.sin(ang) * rad))
            arcade.draw_polygon_filled(pts, (255, 210, 80))
            arcade.draw_polygon_outline(pts, arcade.color.WHITE, 3)
            shine = (math.sin(self.t * 4) + 1) / 2
            arcade.draw_circle_filled(x, head_y + 72 * s, 11 * s * (0.5 + 0.5 * shine),
                                      (255, 255, 255, int(200 * shine)))
        elif self.accessory == 2:
            sx, sy = x + 64 * s, head_y + 84 * s
            for i in range(6):
                a = i * math.pi / 3 + self.t
                arcade.draw_line(sx, sy,
                                 sx + math.cos(a) * 30 * s,
                                 sy + math.sin(a) * 30 * s,
                                 arcade.color.WHITE, 3)
                bx = sx + math.cos(a) * 17 * s
                by = sy + math.sin(a) * 17 * s
                for k in (-0.7, 0.7):
                    arcade.draw_line(
                        bx, by,
                        bx + math.cos(a + k) * 10 * s,
                        by + math.sin(a + k) * 10 * s,
                        arcade.color.WHITE, 2
                    )
        elif self.accessory == 3:
            for i in range(3):
                sx = x - 48 * s + i * 48 * s
                sy = head_y + 102 * s
                pulse = 0.8 + 0.2 * math.sin(self.t * 4 + i)
                pts = []
                for k in range(10):
                    ang = -math.pi / 2 + k * math.pi / 5
                    rad = 17 * s * pulse if k % 2 == 0 else 8 * s * pulse
                    pts.append((sx + math.cos(ang) * rad, sy + math.sin(ang) * rad))
                arcade.draw_polygon_filled(pts, (255, 230, 120))
        elif self.accessory == 4:
            bx, by = x + 64 * s, head_y + 82 * s
            wave = math.sin(self.t * 4) * 3
            arcade.draw_circle_filled(bx - 15 * s, by + wave, 17 * s, (255, 130, 180))
            arcade.draw_circle_filled(bx + 15 * s, by - wave, 17 * s, (255, 130, 180))
            arcade.draw_circle_filled(bx, by, 9 * s, (255, 200, 220))

        if self.sel_hairstyle > 0:
            arcade.draw_circle_outline(x, head_y + 35 * s, 66 * s + 22 * self.sel_hairstyle,
                                       (255, 255, 255, int(150 * self.sel_hairstyle)), 3)
        if self.sel_dress > 0:
            arcade.draw_ellipse_filled(x, y - 110 * s, 200 * s,
                                       150 * s * self.sel_dress * 0.5,
                                       (255, 255, 255, int(60 * self.sel_dress)))
        if self.sel_accessory > 0:
            arcade.draw_circle_outline(x, head_y + 62 * s, 86 * s + 32 * self.sel_accessory,
                                       (255, 255, 255, int(150 * self.sel_accessory)), 3)

        for sp in self.sparkles:
            k = sp["life"] / sp["max_life"]
            arcade.draw_circle_filled(sp["x"], sp["y"], sp["size"] * k,
                                      (*sp["color"], int(255 * k)))
            arcade.draw_circle_filled(sp["x"], sp["y"], sp["size"] * k * 1.8,
                                      (*sp["color"], int(60 * k)))


class DressUpView(arcade.View):
    def __init__(self):
        super().__init__()
        self.t = 0.0
        self.maiden = SnowMaiden(SCREEN_WIDTH // 2 + 200, SCREEN_HEIGHT // 2 + 40, scale=1.05)
        self.done = False
        self.done_timer = 0.0

        self.hair_buttons = []
        self.dress_buttons = []
        self.accessory_buttons = []
        self.pattern_buttons = []
        self.cape_buttons = []
        self.belt_buttons = []
        self._build_buttons()

        self.selected = {
            "hair": -1,
            "dress": -1,
            "accessory": -1,
            "pattern": -1,
            "cape": -1,
            "belt": -1,
        }

    def _build_buttons(self):
        for i, name in enumerate(["Коса", "Локоны", "Пучок", "Хвост"]):
            self.hair_buttons.append((20 + (i % 2) * 145, 100 + (i // 2) * 48, 135, 40, name, i))
        for i, name in enumerate(["Голубое", "Красное", "Белое", "Сириус", "Мята"]):
            self.dress_buttons.append((20 + (i % 3) * 100, 10 + (i // 3) * 42, 92, 36, name, i))
        for i, name in enumerate(["Без", "Снежинка", "Звёзды", "Бант"]):
            self.accessory_buttons.append((20 + (i % 3) * 100, 210 + (i // 3) * 42, 92, 36, name, i))
        for i, name in enumerate(["Без", "Снежинки", "Полосы", "Сердечки"]):
            self.pattern_buttons.append((20 + (i % 2) * 145, 310 + (i // 2) * 48, 135, 40, name, i))
        for i, name in enumerate(["Без", "Белая", "Пушистая", "Узорная"]):
            self.cape_buttons.append((20 + (i % 2) * 145, 420 + (i // 2) * 48, 135, 40, name, i))
        for i, name in enumerate(["Без", "Белый", "Золотой", "Розовый"]):
            self.belt_buttons.append((20 + (i % 2) * 145, 530 + (i // 2) * 48, 135, 40, name, i))

    def on_show_view(self):
        arcade.set_background_color((40, 25, 70))

    def on_draw(self):
        self.clear()

        for i in range(20):
            shift = math.sin(self.t * 0.7 + i * 0.15) * 8
            c = (40 + i + int(shift), 25 + i, 70 + i)
            arcade.draw_lbwh_rectangle_filled(0, i * SCREEN_HEIGHT / 20,
                                              SCREEN_WIDTH, SCREEN_HEIGHT / 20 + 1, c)

        for i in range(16):
            ang = self.t * 0.4 + i * math.pi / 8
            px = SCREEN_WIDTH // 2 + math.cos(ang) * 470
            py = SCREEN_HEIGHT // 2 + math.sin(ang) * 300
            arcade.draw_circle_filled(px, py, 3, (255, 255, 255, 90))

        pulse = 1.0 + 0.04 * math.sin(self.t * 3)
        arcade.draw_text("Наряди Снегурочку!", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 40,
                         (255, 230, 245), int(30 * pulse), anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)

        self.maiden.draw()

        self._draw_section("Причёска", 20, 95, (255, 200, 230))
        self._draw_buttons(self.hair_buttons, (255, 200, 230), self.selected["hair"])

        self._draw_section("Платье", 20, 0, (180, 220, 255))
        self._draw_buttons(self.dress_buttons, (180, 220, 255), self.selected["dress"])

        self._draw_section("Аксессуар", 20, 205, (255, 240, 180))
        self._draw_buttons(self.accessory_buttons, (255, 240, 180), self.selected["accessory"])

        self._draw_section("Узор", 20, 305, (255, 180, 220))
        self._draw_buttons(self.pattern_buttons, (255, 180, 220), self.selected["pattern"])

        self._draw_section("Накидка", 20, 415, (180, 230, 255))
        self._draw_buttons(self.cape_buttons, (180, 230, 255), self.selected["cape"])

        self._draw_section("Пояс", 20, 525, (255, 220, 150))
        self._draw_buttons(self.belt_buttons, (255, 220, 150), self.selected["belt"])

        if not self.done:
            arcade.draw_lbwh_rectangle_filled(SCREEN_WIDTH - 210, SCREEN_HEIGHT - 100,
                                              180, 50, (220, 80, 130))
            arcade.draw_lbwh_rectangle_outline(SCREEN_WIDTH - 210, SCREEN_HEIGHT - 100,
                                               180, 50, (255, 220, 240), 3)
            arcade.draw_text("Готово!", SCREEN_WIDTH - 120, SCREEN_HEIGHT - 75,
                             (255, 255, 255), 20, anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)

        arcade.draw_lbwh_rectangle_filled(SCREEN_WIDTH - 160, 20, 140, 40, (60, 20, 80, 220))
        arcade.draw_lbwh_rectangle_outline(SCREEN_WIDTH - 160, 20, 140, 40, (255, 180, 220), 2)
        arcade.draw_text("← Назад", SCREEN_WIDTH - 90, 40, (255, 220, 240), 16,
                         anchor_x="center", anchor_y="center", font_name="Arial", bold=True)

        if self.done:
            alpha = min(170, int(self.done_timer * 400))
            arcade.draw_lbwh_rectangle_filled(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT, (0, 0, 0, alpha))
            text_alpha = min(255, int(self.done_timer * 400))
            arcade.draw_text("Какой чудесный образ!", SCREEN_WIDTH // 2,
                             SCREEN_HEIGHT // 2 + 100, (255, 230, 245, text_alpha), 40,
                             anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)
            arcade.draw_text("Тебе очень идёт этот наряд!", SCREEN_WIDTH // 2,
                             SCREEN_HEIGHT // 2 + 30, (255, 210, 230, text_alpha), 24,
                             anchor_x="center", anchor_y="center")
            arcade.draw_text("Ты настоящая Снегурочка — самая красивая!", SCREEN_WIDTH // 2,
                             SCREEN_HEIGHT // 2 - 20, (255, 240, 250, text_alpha), 22,
                             anchor_x="center", anchor_y="center")
            arcade.draw_text("Нажми R, чтобы нарядить снова, или ESC — назад",
                             SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 90,
                             (255, 200, 230, text_alpha), 16, anchor_x="center", anchor_y="center")

    def _draw_section(self, text, x, y, color):
        arcade.draw_text(text, x, y, color, 14, anchor_x="left", anchor_y="center",
                         font_name="Arial", bold=True)

    def _draw_buttons(self, buttons, outline_color, selected_idx=-1):
        for (x, y, w, h, name, idx) in buttons:
            is_selected = (idx == selected_idx)
            base = (110, 70, 160) if is_selected else (70, 40, 110)
            outline = (255, 255, 180) if is_selected else outline_color
            arcade.draw_lbwh_rectangle_filled(x, y, w, h, (*base, 220))
            arcade.draw_lbwh_rectangle_outline(x, y, w, h, outline, 3 if is_selected else 2)
            if is_selected:
                pulse = 0.5 + 0.5 * math.sin(self.t * 5)
                arcade.draw_lbwh_rectangle_outline(
                    x - 3, y - 3, w + 6, h + 6,
                    (255, 255, 180, int(120 * pulse)), 2
                )
            arcade.draw_text(name, x + w / 2, y + h / 2, (255, 255, 255), 12,
                             anchor_x="center", anchor_y="center", font_name="Arial")

    def on_update(self, dt):
        self.t += dt
        self.maiden.update(dt)
        if self.done:
            self.done_timer += dt

    def on_mouse_press(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT:
            return

        if SCREEN_WIDTH - 160 <= x <= SCREEN_WIDTH - 20 and 20 <= y <= 60:
            self.window.show_view(self.window.winter)
            return

        if not self.done and SCREEN_WIDTH - 210 <= x <= SCREEN_WIDTH - 30 and \
                SCREEN_HEIGHT - 100 <= y <= SCREEN_HEIGHT - 50:
            self.done = True
            self.done_timer = 0.0
            return

        if self.done:
            return

        for buttons, key, setter in [
            (self.hair_buttons, "hair", self.maiden.set_hairstyle),
            (self.dress_buttons, "dress", self.maiden.set_dress),
            (self.accessory_buttons, "accessory", self.maiden.set_accessory),
            (self.pattern_buttons, "pattern", self.maiden.set_pattern),
            (self.cape_buttons, "cape", self.maiden.set_cape),
            (self.belt_buttons, "belt", self.maiden.set_belt),
        ]:
            for (bx, by, bw, bh, name, idx) in buttons:
                if bx <= x <= bx + bw and by <= y <= by + bh:
                    setter(idx)
                    self.selected[key] = idx
                    return

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.window.winter)
        if key == arcade.key.R and self.done:
            self.done = False
            self.done_timer = 0.0
            self.maiden = SnowMaiden(SCREEN_WIDTH // 2 + 200, SCREEN_HEIGHT // 2 + 40, scale=1.05)
            self.selected = {k: -1 for k in self.selected}


class CuteDog:
    """Маленькая собачка на основном экране."""

    def __init__(self, x, y, scale=1.0):
        self.x = x
        self.y = y
        self.scale = scale
        self.t = 0.0
        self.happy = 0.0

    def contains(self, x, y):
        return (abs(x - self.x) < 55 * self.scale and
                abs(y - self.y - 40 * self.scale) < 85 * self.scale)

    def hit(self):
        self.happy = 1.0

    def update(self, dt):
        self.t += dt
        if self.happy > 0:
            self.happy = max(0.0, self.happy - dt * 2)

    def draw(self):
        s = self.scale
        x = self.x
        y = self.y + math.sin(self.t * 2) * 3

        # Тень
        arcade.draw_ellipse_filled(x, self.y - 10, 110 * s, 20 * s, (0, 0, 0, 50))

        # Хвост (виляет)
        tail_wave = math.sin(self.t * 6) * 22
        arcade.draw_line(x + 40 * s, y + 10 * s,
                         x + 85 * s, y + 35 * s + tail_wave,
                         (200, 160, 120), max(2, int(12 * s)))
        arcade.draw_circle_filled(x + 85 * s, y + 35 * s + tail_wave,
                                  9 * s, (240, 220, 190))

        # Тело
        arcade.draw_ellipse_filled(x, y + 25 * s, 75 * s, 55 * s, (200, 160, 120))
        arcade.draw_ellipse_filled(x, y + 22 * s, 48 * s, 35 * s, (240, 220, 190))

        # Лапки
        arcade.draw_ellipse_filled(x - 22 * s, y, 26 * s, 14 * s, (240, 220, 190))
        arcade.draw_ellipse_filled(x + 22 * s, y, 26 * s, 14 * s, (240, 220, 190))

        # Голова
        head_y = y + 65 * s + math.sin(self.t * 2) * 2
        arcade.draw_circle_filled(x, head_y, 33 * s, (200, 160, 120))

        # Ушки (висячие)
        ear_wave = math.sin(self.t * 3) * 4
        arcade.draw_ellipse_filled(x - 32 * s, head_y + 5 * s + ear_wave, 16 * s, 30 * s, (170, 130, 90))
        arcade.draw_ellipse_filled(x + 32 * s, head_y + 5 * s - ear_wave, 16 * s, 30 * s, (170, 130, 90))

        # Мордочка
        arcade.draw_ellipse_filled(x, head_y - 7 * s, 36 * s, 24 * s, (240, 220, 190))

        # Глазки (моргание)
        blink = 1.0
        if math.sin(self.t * 1.2) > 0.97:
            blink = 0.15
        arcade.draw_ellipse_filled(x - 12 * s, head_y + 4 * s, 8 * s, 9 * s * blink, (30, 20, 30))
        arcade.draw_ellipse_filled(x + 12 * s, head_y + 4 * s, 8 * s, 9 * s * blink, (30, 20, 30))
        if blink > 0.5:
            arcade.draw_circle_filled(x - 13 * s, head_y + 6 * s, 2 * s, arcade.color.WHITE)
            arcade.draw_circle_filled(x + 11 * s, head_y + 6 * s, 2 * s, arcade.color.WHITE)

        # Носик
        arcade.draw_circle_filled(x, head_y - 8 * s, 4 * s, (60, 30, 30))

        # Ротик
        arcade.draw_arc_outline(x, head_y - 14 * s, 16 * s, 10 * s,
                                (180, 100, 80), 200, 340, max(1, int(2 * s)))

        # Язычок (при радости)
        if self.happy > 0.2:
            arcade.draw_ellipse_filled(x, head_y - 20 * s, 8 * s, 10 * s, (255, 130, 150))

        # Бровки
        arcade.draw_arc_outline(x - 12 * s, head_y + 14 * s, 10 * s, 5 * s,
                                (150, 110, 80), 20, 160, max(1, int(2 * s)))
        arcade.draw_arc_outline(x + 12 * s, head_y + 14 * s, 10 * s, 5 * s,
                                (150, 110, 80), 20, 160, max(1, int(2 * s)))


class DogView(arcade.View):
    """Полноэкранный вид с собакой и надписью «Это мой пёсик»."""

    def __init__(self):
        super().__init__()
        self.t = 0.0
        self.dog = CuteDog(SCREEN_WIDTH // 2, 160, scale=3.2)
        self.hearts = []
        self.stars = []
        self._init_stars()

    def _init_stars(self):
        for _ in range(90):
            self.stars.append({
                "x": random.uniform(0, SCREEN_WIDTH),
                "y": random.uniform(0, SCREEN_HEIGHT),
                "size": random.uniform(1.5, 4.5),
                "phase": random.uniform(0, 2 * math.pi),
                "speed": random.uniform(0.4, 1.8),
            })

    def on_show_view(self):
        arcade.set_background_color((25, 20, 40))

    def on_update(self, dt):
        self.t += dt
        for s in self.stars:
            s["phase"] += s["speed"] * dt
        self.dog.update(dt)

        for h in self.hearts:
            h["y"] += h["vy"] * dt
            h["x"] += h["vx"] * dt
            h["life"] -= dt
        self.hearts = [h for h in self.hearts if h["life"] > 0]

        if random.random() < 0.05:
            self.hearts.append({
                "x": SCREEN_WIDTH // 2 + random.uniform(-200, 200),
                "y": SCREEN_HEIGHT // 2,
                "vx": random.uniform(-20, 20),
                "vy": random.uniform(50, 100),
                "life": random.uniform(1.5, 3.0),
                "max_life": 3.0,
                "size": random.uniform(8, 15),
                "color": random.choice([
                    (255, 120, 160), (255, 180, 210), (255, 220, 230)
                ])
            })

    def on_draw(self):
        self.clear()

        for i in range(30):
            t = i / 30
            r = int(25 + 40 * t)
            g = int(20 + 30 * t)
            b = int(40 + 80 * t)
            arcade.draw_lbwh_rectangle_filled(0, i * SCREEN_HEIGHT / 30,
                                              SCREEN_WIDTH, SCREEN_HEIGHT / 30 + 1,
                                              (r, g, b))

        for s in self.stars:
            pulse = 0.5 + 0.5 * math.sin(s["phase"])
            arcade.draw_circle_filled(s["x"], s["y"], s["size"] * pulse,
                                      (255, 255, 255, int(170 * pulse)))

        self.dog.draw()

        for h in self.hearts:
            k = h["life"] / h["max_life"]
            ss = h["size"] * k
            c = (*h["color"], int(255 * k))
            arcade.draw_circle_filled(h["x"] - ss * 0.5, h["y"] + ss * 0.3, ss * 0.6, c)
            arcade.draw_circle_filled(h["x"] + ss * 0.5, h["y"] + ss * 0.3, ss * 0.6, c)
            arcade.draw_triangle_filled(
                h["x"] - ss * 1.05, h["y"] + ss * 0.1,
                h["x"] + ss * 1.05, h["y"] + ss * 0.1,
                h["x"], h["y"] - ss * 1.1, c
            )

        pulse = 1.0 + 0.05 * math.sin(self.t * 3)
        arcade.draw_text("Это Я)", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 120,
                         (255, 240, 250), int(76 * pulse),
                         anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)
        arcade.draw_text("🐶", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 210,
                         (255, 220, 150), int(64 * pulse),
                         anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)

        arcade.draw_lbwh_rectangle_filled(20, SCREEN_HEIGHT - 60, 130, 40, (60, 20, 80, 220))
        arcade.draw_lbwh_rectangle_outline(20, SCREEN_HEIGHT - 60, 130, 40, (255, 180, 220), 2)
        arcade.draw_text("← Назад", 85, SCREEN_HEIGHT - 40, (255, 220, 240), 16,
                         anchor_x="center", anchor_y="center", font_name="Arial", bold=True)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            if 20 <= x <= 150 and SCREEN_HEIGHT - 60 <= y <= SCREEN_HEIGHT - 20:
                self.window.show_view(self.window.winter)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.window.winter)


class Lantern:
    def __init__(self, x, y, color, phase):
        self.x = x
        self.y = y
        self.color = color
        self.phase = phase
        self.t = 0.0

    def update(self, dt):
        self.t += dt

    def draw(self):
        pulse = 0.5 + 0.5 * math.sin(self.t * 3 + self.phase)
        # Увеличенный ореол
        arcade.draw_circle_filled(self.x, self.y, 18, (*self.color, 70))
        # Лампочка крупнее
        arcade.draw_circle_filled(self.x, self.y, 10, (*self.color, int(180 + 70 * pulse)))
        arcade.draw_circle_filled(self.x - 3, self.y + 3, 3.5, (255, 255, 255, int(200 * pulse)))


class BackgroundStar:
    def __init__(self):
        self.x = random.uniform(0, SCREEN_WIDTH)
        self.y = random.uniform(SCREEN_HEIGHT // 2, SCREEN_HEIGHT)
        self.size = random.uniform(2, 5)  # было 1–3
        self.phase = random.uniform(0, 2 * math.pi)
        self.speed = random.uniform(0.5, 2.0)
        self.t = 0.0

    def update(self, dt):
        self.t += dt
        self.phase += self.speed * dt

    def draw(self):
        pulse = 0.5 + 0.5 * math.sin(self.phase)
        arcade.draw_circle_filled(self.x, self.y, self.size * pulse,
                                  (255, 255, 255, int(200 * pulse)))


class SmallTree:
    def __init__(self, x, y, scale=1.0):
        self.x = x
        self.y = y
        self.scale = scale
        self.t = 0.0
        self._toys = []
        self._spawn_toys()

    def _spawn_toys(self):
        colors = [
            (255, 80, 80), (255, 200, 80), (120, 220, 255),
            (200, 120, 255), (120, 255, 160), (255, 140, 200)
        ]
        # (высота основания яруса, полуширина)
        tiers = [(20, 70), (60, 54), (100, 38)]
        for base_y, half_w in tiers:
            for _ in range(3):
                ox = random.uniform(-half_w * 0.75, half_w * 0.75)
                oy = base_y + random.uniform(8, 45)
                self._toys.append({
                    "ox": ox,
                    "oy": oy,
                    "r": random.uniform(3.5, 6.5),
                    "color": random.choice(colors),
                    "phase": random.uniform(0, math.tau),
                    "speed": random.uniform(2.0, 5.0),
                })

    def update(self, dt):
        self.t += dt
        for toy in self._toys:
            toy["phase"] += toy["speed"] * dt

    def draw(self):
        s = self.scale * 1.4
        x = self.x
        y = self.y

        # Ствол
        arcade.draw_lbwh_rectangle_filled(
            x - 8 * s, y, 16 * s, 28 * s,
            arcade.color.SADDLE_BROWN
        )

        # Ярусы ёлки
        for yy_off, hw in [(20, 70), (60, 54), (100, 38)]:
            yy = y + yy_off * s
            arcade.draw_triangle_filled(
                x - hw * s, yy,
                x + hw * s, yy,
                x, yy + 70 * s,
                (20, 70, 50)
            )

        # Украшения (мигающие)
        for toy in self._toys:
            p = 0.5 + 0.5 * math.sin(toy["phase"])
            alpha = int(140 + 115 * p)
            r = toy["r"] * s * (0.8 + 0.25 * p)
            tx = x + toy["ox"] * s
            ty = y + toy["oy"] * s
            arcade.draw_circle_filled(tx, ty, r * 1.7, (*toy["color"], int(45 * p)))
            arcade.draw_circle_filled(tx, ty, r, (*toy["color"], alpha))
            arcade.draw_circle_filled(tx - r * 0.3, ty + r * 0.3, r * 0.28, (255, 255, 255, 200))

        # Звезда наверху
        pulse = 0.5 + 0.5 * math.sin(self.t * 3)
        arcade.draw_circle_filled(
            x, y + 175 * s, 8 * s,
            (255, 220, 100, int(150 + 100 * pulse))
        )


class SnowMound:
    """Снежный сугроб."""

    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def draw(self):
        arcade.draw_ellipse_filled(self.x, self.y, self.width, self.height, (255, 255, 255, 220))
        arcade.draw_ellipse_filled(self.x - self.width * 0.15, self.y + self.height * 0.15,
                                   self.width * 0.5, self.height * 0.6, (255, 255, 255, 255))


class BackgroundHouse:
    """Домик вдалеке."""

    def __init__(self, x, y, scale=1.0):
        self.x = x
        self.y = y
        self.scale = scale
        self.t = 0.0

    def update(self, dt):
        self.t += dt

    def draw(self):
        s = self.scale
        x, y = self.x, self.y

        # Корпус
        arcade.draw_lbwh_rectangle_filled(x - 50 * s, y, 100 * s, 70 * s, (120, 90, 70))
        # Крыша
        arcade.draw_triangle_filled(
            x - 60 * s, y + 70 * s,
            x + 60 * s, y + 70 * s,
            x, y + 120 * s,
            (90, 60, 50)
        )
        # Снег на крыше
        arcade.draw_triangle_filled(
            x - 55 * s, y + 75 * s,
            x + 55 * s, y + 75 * s,
            x, y + 118 * s,
            (255, 255, 255)
        )
        # Окошко со светом
        pulse = 0.5 + 0.5 * math.sin(self.t * 2)
        arcade.draw_lbwh_rectangle_filled(x - 15 * s, y + 30 * s, 30 * s, 25 * s,
                                          (255, 230, 120, int(200 + 55 * pulse)))
        # Рама окна
        arcade.draw_line(x, y + 30 * s, x, y + 55 * s, (80, 50, 40), max(1, int(2 * s)))
        arcade.draw_line(x - 15 * s, y + 42 * s, x + 15 * s, y + 42 * s, (80, 50, 40), max(1, int(2 * s)))
        # Дым из трубы
        for i in range(3):
            smoke_x = x + 35 * s + math.sin(self.t * 2 + i) * 8 * s
            smoke_y = y + 120 * s + i * 20 * s + (self.t * 15) % 20
            arcade.draw_circle_filled(smoke_x, smoke_y, (8 - i * 2) * s, (255, 255, 255, 120 - i * 30))

    def contains(self, x, y):
        s = self.scale
        return (self.x - 140 * s <= x <= self.x + 140 * s
                and self.y - 80 * s <= y <= self.y + 160 * s)


class Moon:
    """Большая луна с ореолом."""

    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius
        self.t = 0.0

    def update(self, dt):
        self.t += dt

    def draw(self):
        pulse = 0.5 + 0.5 * math.sin(self.t * 1.5)
        # Ореол
        arcade.draw_circle_filled(self.x, self.y, self.radius * 2.2,
                                  (255, 250, 220, int(20 + 15 * pulse)))
        arcade.draw_circle_filled(self.x, self.y, self.radius * 1.6,
                                  (255, 250, 220, int(30 + 20 * pulse)))
        # Луна
        arcade.draw_circle_filled(self.x, self.y, self.radius, (255, 250, 220))
        # Кратеры
        arcade.draw_circle_filled(self.x - self.radius * 0.3, self.y + self.radius * 0.2,
                                  self.radius * 0.15, (230, 225, 200, 200))
        arcade.draw_circle_filled(self.x + self.radius * 0.25, self.y - self.radius * 0.1,
                                  self.radius * 0.1, (230, 225, 200, 200))
        arcade.draw_circle_filled(self.x, self.y + self.radius * 0.4,
                                  self.radius * 0.08, (230, 225, 200, 200))


class FlyingDeer:
    """Летящий олень в упряжке Деда Мороза."""

    def __init__(self, x, y, scale=1.0, phase=0.0):
        self.x = x
        self.y = y
        self.scale = scale
        self.t = 0.0
        self.phase = phase
        self.base_y = y

    def update(self, dt):
        self.t += dt
        # Плавное покачивание вверх-вниз
        self.y = self.base_y + math.sin(self.t * 2 + self.phase) * 8
        # Медленное движение вперёд
        self.x += 40 * dt

    def draw(self):
        s = self.scale
        x = self.x
        y = self.y

        # Тело
        arcade.draw_ellipse_filled(x, y, 60 * s, 32 * s, (170, 120, 80))
        # Шея
        arcade.draw_line(x + 20 * s, y + 8 * s, x + 38 * s, y + 28 * s,
                         (170, 120, 80), max(2, int(10 * s)))
        # Голова
        arcade.draw_circle_filled(x + 40 * s, y + 30 * s, 12 * s, (170, 120, 80))
        # Мордочка
        arcade.draw_ellipse_filled(x + 48 * s, y + 26 * s, 14 * s, 10 * s, (200, 150, 110))
        # Нос
        arcade.draw_circle_filled(x + 54 * s, y + 28 * s, 3 * s, (40, 20, 20))
        # Глаз
        arcade.draw_circle_filled(x + 44 * s, y + 34 * s, 2.5 * s, (30, 20, 20))

        # Рога
        horn_wave = math.sin(self.t * 3 + self.phase) * 3
        for dx in (-1, 1):
            arcade.draw_line(
                x + 40 * s, y + 40 * s,
                x + (36 + dx * 6) * s, y + 58 * s + horn_wave,
                (120, 80, 50), max(2, int(3 * s))
            )
            arcade.draw_line(
                x + (36 + dx * 6) * s, y + 58 * s + horn_wave,
                x + (30 + dx * 12) * s, y + 70 * s,
                (120, 80, 50), max(2, int(2 * s))
            )
            arcade.draw_line(
                x + (36 + dx * 6) * s, y + 58 * s + horn_wave,
                x + (44 + dx * 12) * s, y + 66 * s,
                (120, 80, 50), max(2, int(2 * s))
            )

        # Ноги (скачут)
        for i, leg_x in enumerate((-15, -5, 10, 20)):
            swing = math.sin(self.t * 6 + i) * 6 * s
            arcade.draw_line(
                x + leg_x * s, y - 5 * s,
                x + (leg_x + swing) * s, y - 28 * s,
                (120, 80, 50), max(2, int(4 * s))
            )

        # Хвостик
        tail_wave = math.sin(self.t * 5) * 4
        arcade.draw_line(x - 30 * s, y + 5 * s, x - 42 * s, y + 10 * s + tail_wave,
                         (200, 180, 150), max(2, int(4 * s)))


class SantaSleigh:
    """Сани с Дедом Морозом и упряжкой оленей."""

    def __init__(self, x, y, scale=1.0):
        self.x = x
        self.y = y
        self.scale = scale
        self.t = 0.0
        self.deer = [
            FlyingDeer(x + 90 * scale, y - 10 * scale, scale * 0.8, 0.0),
            FlyingDeer(x + 140 * scale, y - 20 * scale, scale * 0.8, 1.0),
        ]
        self.sound_cooldown = 0.0
        self.sound_cooldown_max = 21.0

    def update(self, dt):
        self.t += dt
        self.sound_cooldown -= dt
        if self.sound_cooldown >= 0:
            self.sound_cooldown = max(0.0, self.sound_cooldown - dt)
        self.x += 40 * dt
        self.y = self.y + math.sin(self.t * 2) * 2
        for d in self.deer:
            d.base_y = self.y - 10 * self.scale
            d.update(dt)
            d.x = self.x + 90 * self.scale

        # Если улетели за правый край — возвращаем слева
        if self.x > SCREEN_WIDTH + 100:
            self.x = -200
            for d in self.deer:
                d.x = self.x + 90 * self.scale

    def contains(self, x, y):
        s = self.scale
        # Область клика: сани + Дед Мороз
        return (self.x - 30 * s <= x <= self.x + 60 * s and
                self.y - 20 * s <= y <= self.y + 80 * s)

    def draw(self):
        s = self.scale
        x = self.x
        y = self.y

        # Олени
        for d in self.deer:
            d.draw()

        # Упряжь (линии от саней к оленям)
        arcade.draw_line(x + 30 * s, y + 5 * s, self.deer[0].x - 20 * s, self.deer[0].y + 5 * s,
                         (80, 40, 40), max(1, int(2 * s)))
        arcade.draw_line(self.deer[0].x - 20 * s, self.deer[0].y + 5 * s,
                         self.deer[1].x - 20 * s, self.deer[1].y + 5 * s,
                         (80, 40, 40), max(1, int(2 * s)))

        # Сани
        arcade.draw_arc_outline(x - 10 * s, y, 80 * s, 40 * s, (120, 60, 30), 0, 180, max(2, int(4 * s)))
        arcade.draw_lbwh_rectangle_filled(x - 20 * s, y - 5 * s, 60 * s, 8 * s, (150, 90, 50))
        # Полозья
        arcade.draw_line(x - 25 * s, y - 10 * s, x + 40 * s, y - 10 * s,
                         (80, 40, 20), max(2, int(3 * s)))

        # Дед Мороз в санях
        ded_x = x - 5 * s
        ded_y = y + 5 * s
        # Шуба
        arcade.draw_triangle_filled(
            ded_x - 16 * s, ded_y,
            ded_x + 16 * s, ded_y,
            ded_x, ded_y + 34 * s,
            arcade.color.CRIMSON
        )
        # Голова
        arcade.draw_circle_filled(ded_x, ded_y + 40 * s, 10 * s, (255, 220, 185))
        # Борода
        arcade.draw_ellipse_filled(ded_x, ded_y + 26 * s, 18 * s, 22 * s, (255, 255, 255))
        # Шапка
        arcade.draw_triangle_filled(
            ded_x - 12 * s, ded_y + 48 * s,
            ded_x + 12 * s, ded_y + 48 * s,
            ded_x + 4 * s, ded_y + 66 * s,
            arcade.color.CRIMSON
        )
        arcade.draw_lbwh_rectangle_filled(ded_x - 13 * s, ded_y + 44 * s, 26 * s, 6 * s, arcade.color.WHITE)


# ===================== ВИД: ЗИМНЯЯ СЦЕНА =====================

class NewYearView(arcade.View):
    def __init__(self):
        super().__init__()
        self.snow = [Snowflake() for _ in range(180)]
        self.hearts = [Heart() for _ in range(16)]
        self.t = 0
        self.tree_base_x = SCREEN_WIDTH // 2
        self.tree_base_y = 180
        self.tree_height = 480
        self.ded = DedMoroz(SCREEN_WIDTH // 2 - 380, 210, scale=0.9)

        self.gifts = [
            Gift(SCREEN_WIDTH // 2 - 240, 110, arcade.color.HOT_PINK,
                 "", action="catch"),
            Gift(SCREEN_WIDTH // 2 + 240, 110, arcade.color.MEDIUM_TURQUOISE,
                 "", action="memory"),
            Gift(SCREEN_WIDTH // 2 - 80, 60, arcade.color.ORANGE,
                 "", action="reaction"),
            Gift(SCREEN_WIDTH // 2 + 80, 60, arcade.color.MEDIUM_PURPLE,
                 "", action="dressup"),
            Gift(SCREEN_WIDTH // 2 + 80 + 80, 90, arcade.color.PINK,
                 "", action="lab"),
            Gift(SCREEN_WIDTH // 2 - 240 + 80, 90, arcade.color.GREEN,
                 "", action="main"),
            Gift(SCREEN_WIDTH // 2 - 240 + 80 + 80 + 80, 30, arcade.color.BABY_BLUE,
                 "", action="paint"),
            Gift(SCREEN_WIDTH // 2 - 240 + 80 + 80 + 80 + 300, 30, arcade.color.RED,
                 "", action="cat")
        ]

        self.decor = []
        for _ in range(32):
            self._add_decor()

        self.star_pos = (self.tree_base_x, self.tree_base_y + self.tree_height - 10)
        self.star_radius = 30

        self.tree_balls = []
        ball_colors = [
            (255, 80, 120), (255, 180, 60), (120, 200, 255),
            (180, 120, 255), (120, 230, 180), (255, 140, 200),
            (255, 220, 100), (140, 200, 255),
        ]
        ball_positions = [
            (self.tree_base_x - 130, self.tree_base_y + 70),
            (self.tree_base_x + 130, self.tree_base_y + 70),
            (self.tree_base_x - 85, self.tree_base_y + 150),
            (self.tree_base_x + 85, self.tree_base_y + 150),
            (self.tree_base_x - 50, self.tree_base_y + 230),
            (self.tree_base_x + 50, self.tree_base_y + 230),
            (self.tree_base_x - 25, self.tree_base_y + 310),
            (self.tree_base_x + 25, self.tree_base_y + 310),
        ]
        for (bx, by), color in zip(ball_positions, ball_colors):
            self.tree_balls.append(TreeBall(bx, by, 20, color))

        self.snowman = Snowman(SCREEN_WIDTH - 180, 110, scale=1.0)
        self.sleigh = SantaSleigh(-200, SCREEN_HEIGHT - 220, 1.0)
        self.fox = CuteFox(SCREEN_WIDTH // 2 + 360, 90, scale=1.3)
        self.dog = CuteDog(SCREEN_WIDTH // 2 - 600 + 30, 50, scale=1.5)
        self.moon = Moon(SCREEN_WIDTH - 220, SCREEN_HEIGHT - 190, 110)

        self.bg_stars = [BackgroundStar() for _ in range(90)]

        self.small_trees = [
            SmallTree(120, 100, 1.8),
            SmallTree(300, 90, 1.5),
            SmallTree(SCREEN_WIDTH - 300, 90, 1.5),
            SmallTree(SCREEN_WIDTH - 120, 100, 1.9),
            SmallTree(SCREEN_WIDTH // 2 - 500, 80, 1.3),
            SmallTree(SCREEN_WIDTH // 2 + 500, 80, 1.3),
        ]

        self.snow_mounds = [
            SnowMound(220, 50, 420, 110),
            SnowMound(760, 40, 500, 120),
            SnowMound(1280, 50, 440, 115),
            SnowMound(1540, 45, 460, 118),
        ]

        self.house = BackgroundHouse(SCREEN_WIDTH - 50, 100, 1)

        # Гирлянда по верхнему краю (больше лампочек и крупнее)
        self.lanterns = []
        garland_colors = [
            (255, 80, 100), (255, 200, 80), (120, 220, 160),
            (120, 180, 255), (220, 140, 255), (255, 150, 200)
        ]
        steps = 32
        for i in range(steps):
            t = i / (steps - 1)
            x = 50 + (SCREEN_WIDTH - 100) * t
            y = SCREEN_HEIGHT - 30 - math.sin(t * math.pi) * 55
            color = garland_colors[i % len(garland_colors)]
            self.lanterns.append(Lantern(x, y, color, i * 0.4))

    def _add_decor(self):
        h = random.uniform(0.15, 0.95)
        y = self.tree_base_y + h * self.tree_height
        max_w = (1 - h) * 230
        x = self.tree_base_x + random.uniform(-max_w, max_w)
        color = random.choice([arcade.color.GOLD, arcade.color.RED,
                               arcade.color.PINK, arcade.color.WHITE, arcade.color.SKY_BLUE])
        self.decor.append((x, y, color, random.uniform(0, 2 * math.pi)))

    def on_show_view(self):
        arcade.set_background_color(BG_TOP)

    def on_draw(self):
        self.clear()
        self._draw_gradient_background()
        # Луна
        self.moon.draw()

        # Звёзды на небе
        for s in self.bg_stars:
            s.draw()

        # Дальние ёлочки
        for tr in self.small_trees:
            tr.draw()

        # Домик
        self.house.draw()

        # Сугробы
        for m in self.snow_mounds:
            m.draw()

        # Гирлянда
        for l in self.lanterns:
            l.draw()
        arcade.draw_circle_filled(SCREEN_WIDTH - 160, SCREEN_HEIGHT - 140, 60, (255, 250, 220, 220))
        arcade.draw_circle_filled(SCREEN_WIDTH - 130, SCREEN_HEIGHT - 120, 55, (20, 25, 60))
        for h in self.hearts:
            h.draw()
        for s in self.snow:
            s.draw()
        self._draw_tree()
        for ball in self.tree_balls:
            ball.draw()
        self.ded.draw()
        for g in self.gifts:
            g.draw()
        self.snowman.draw()
        self.sleigh.draw()
        self.fox.draw()
        self.dog.draw()

        arcade.draw_text("С Новым годом, лисёнок!", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 55,
                         (255, 240, 250), 42, anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)
        arcade.draw_text("Пусть этот год будет таким же светлым, как твоя улыбка",
                         SCREEN_WIDTH // 2, SCREEN_HEIGHT - 105, (255, 225, 240), 20,
                         anchor_x="center", anchor_y="center", font_name="Arial")

    def _draw_gradient_background(self):
        steps = 70
        for i in range(steps):
            t = i / steps
            r = int(BG_TOP[0] + (BG_BOTTOM[0] - BG_TOP[0]) * t)
            g = int(BG_TOP[1] + (BG_BOTTOM[1] - BG_TOP[1]) * t)
            b = int(BG_TOP[2] + (BG_BOTTOM[2] - BG_TOP[2]) * t)
            y = SCREEN_HEIGHT - (i + 1) * (SCREEN_HEIGHT / steps)
            arcade.draw_lbwh_rectangle_filled(0, y, SCREEN_WIDTH,
                                              SCREEN_HEIGHT / steps + 1, (r, g, b))

    def _draw_tree(self):
        bx = self.tree_base_x
        by = self.tree_base_y
        h = self.tree_height
        arcade.draw_lbwh_rectangle_filled(bx - 26, by - 50, 52, 75, arcade.color.SADDLE_BROWN)
        layers = [(by + 25, 230, 190), (by + 150, 180, 190), (by + 280, 130, 190)]
        for y0, half_w, lh in layers:
            arcade.draw_triangle_filled(bx - half_w, y0, bx + half_w, y0,
                                        bx, y0 + lh, TREE_GREEN)
            arcade.draw_triangle_filled(bx - half_w + 22, y0 + 8, bx + half_w - 22, y0 + 8,
                                        bx, y0 + lh - 20, TREE_LIGHT)
        pulse = 1 + 0.08 * math.sin(self.t * 5)
        self._draw_star(bx, by + h - 10, 30 * pulse, (255, 215, 0))
        arcade.draw_circle_outline(bx, by + h - 10, 46 * pulse, (255, 250, 200, 90), 2)
        for (x, y, color, ph) in self.decor:
            k = 0.6 + 0.4 * math.sin(self.t * 4 + ph)
            c = (int(color[0] * k), int(color[1] * k), int(color[2] * k))
            arcade.draw_circle_filled(x, y, 5, c)
            arcade.draw_circle_outline(x, y, 7, (255, 255, 200, 90), 1)
        for i in range(14):
            ang = self.t * 0.5 + i * math.pi / 7
            rx = bx + math.cos(ang) * 280
            ry = by + 250 + math.sin(ang) * 150
            arcade.draw_circle_filled(rx, ry, 3, (255, 255, 255, 160))

    def _draw_star(self, cx, cy, r, color):
        points = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rad = r if i % 2 == 0 else r * 0.45
            points.append((cx + math.cos(ang) * rad, cy + math.sin(ang) * rad))
        arcade.draw_polygon_filled(points, color)
        arcade.draw_circle_filled(cx, cy, r * 0.25, (255, 255, 230))

    def on_update(self, dt):
        self.t += dt
        for s in self.snow:
            s.update(dt)
        for h in self.hearts:
            h.update(dt)
        for g in self.gifts:
            g.update(dt)
        self.ded.update(dt)
        for ball in self.tree_balls:
            ball.update(dt)
        self.snowman.update(dt)
        self.sleigh.update(dt)
        self.fox.update(dt)
        self.dog.update(dt)
        self.moon.update(dt)
        for s in self.bg_stars:
            s.update(dt)
        for tr in self.small_trees:
            tr.update(dt)
        self.house.update(dt)
        for l in self.lanterns:
            l.update(dt)

    def on_mouse_press(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT:
            return

        if self.fox.contains(x, y):
            self.fox.hit()
            self.window.show_view(FoxView())
            return

        if self.house.contains(x, y):
            self.window.show_view(RoomGame())
            return

        if self.sleigh.contains(x, y):
            if self.sleigh.sound_cooldown <= 0:
                if getattr(self.window, "santa_sound", None) is not None:
                    arcade.play_sound(self.window.santa_sound, volume=1)
                self.sleigh.sound_cooldown = 21
            return

        if self.snowman.contains(x, y):
            self.snowman.hit()
            self.window.show_view(SnowmanView())
            return

        if self.dog.contains(x, y):
            self.dog.hit()
            self.window.show_view(DogView())
            return

        if (abs(x - self.ded.x) < 90 * self.ded.scale and
                abs(y - (self.ded.y + 60 * self.ded.scale)) < 140 * self.ded.scale):
            self.window.show_view(DedMorozView())
            return

        for ball in self.tree_balls:
            if ball.contains(x, y):
                ball.hit()
                if getattr(self.window, "ball_sound", None) is not None:
                    arcade.play_sound(self.window.ball_sound, volume=0.6)
                return

        for g in self.gifts:
            if g.contains(x, y):
                g.open()
                if getattr(self.window, "present_sound", None) is not None:
                    arcade.play_sound(self.window.present_sound, volume=0.6)
                if g.action == "catch":
                    self.window.show_view(CandyGame())
                    return
                elif g.action == "memory":
                    self.window.show_view(MemoryView())
                    return
                elif g.action == "reaction":
                    self.window.show_view(DrawRepeatGame())
                    return
                elif g.action == "dressup":
                    self.window.show_view(DressUpView())
                    return
                elif g.action == "lab":
                    a = Labirint()
                    a.setup()
                    self.window.show_view(a)
                    return
                elif g.action == "main":
                    self.window.show_view(MiniMinecraft())
                    return
                elif g.action == "paint":
                    self.window.show_view(MoodPainter())
                    return
                elif g.action == "cat":
                    self.window.show_view(CatGame())
                    return

        sx, sy = self.star_pos
        if math.hypot(x - sx, y - sy) <= self.star_radius * 1.6:
            self.window.show_view(LoveHeartView())


CANVAS_X1 = 180
CANVAS_Y1 = 90
CANVAS_X2 = SCREEN_WIDTH - 20
CANVAS_Y2 = SCREEN_HEIGHT - 20

PALETTE2 = [
    (255, 120, 160), (255, 180, 120), (255, 230, 120),
    (160, 230, 140), (120, 200, 255), (160, 140, 255),
    (255, 100, 100), (255, 160, 220), (120, 255, 220),
    (240, 240, 240), (40, 40, 60), (180, 120, 90),
]

BRUSHES = ["circle", "ring", "star", "stroke", "splash"]
BRUSH_NAMES = ["Круг", "Кольцо", "Звезда", "Мазок", "Брызги"]

MODE_STAMP = "stamp"
MODE_DRAW = "draw"


class Particle3:
    def __init__(self, x, y, color):
        ang = random.uniform(0, math.tau)
        sp = random.uniform(40, 160)
        self.x = x
        self.y = y
        self.vx = math.cos(ang) * sp
        self.vy = math.sin(ang) * sp
        self.life = random.uniform(0.5, 1.0)
        self.max_life = self.life
        self.size = random.uniform(2, 5)
        self.color = color

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy -= 60 * dt
        self.life -= dt

    def draw(self):
        if self.life <= 0:
            return
        k = self.life / self.max_life
        arcade.draw_circle_filled(self.x, self.y, self.size * k, (*self.color, int(255 * k)))


class MoodPainter(arcade.View):
    def __init__(self):
        super().__init__()
        self.strokes = []
        self.particles = []
        self.color_idx = 0
        self.brush_idx = 0
        self.brush_size = 24
        self.symmetry = False
        self.stroke_count = 0
        self.message = ""
        self.message_t = 0.0
        self.t = 0.0
        self.palette_rects = []
        self.brush_rects = []
        self.hover_color = None
        self.hover_brush = None
        self.mouse_x = 0
        self.mouse_y = 0
        self.mode = MODE_STAMP
        self.drawing = False
        self.current_line = None
        self.mouse_down = False

    def _draw_stroke(self, st, alpha=255):
        kind = st["kind"]
        col = st["color"]
        if len(col) == 3:
            col = (*col, alpha)

        if kind == "line":
            pts = st.get("points", [])
            width = max(1, int(st.get("width", 4)))
            if len(pts) >= 2:
                for i in range(len(pts) - 1):
                    arcade.draw_line(pts[i][0], pts[i][1],
                                     pts[i + 1][0], pts[i + 1][1], col, width)
            for (px, py) in pts:
                arcade.draw_circle_filled(px, py, width / 2, col)
            return

        x, y, s = st["x"], st["y"], st["size"]
        rot = st.get("rot", 0)

        if kind == "circle":
            arcade.draw_circle_filled(x, y, s, col)
            arcade.draw_circle_filled(x - s * 0.3, y + s * 0.3, s * 0.3, (255, 255, 255, 120))
        elif kind == "ring":
            arcade.draw_circle_outline(x, y, s, col, max(2, int(s * 0.25)))
        elif kind == "star":
            pts = []
            for i in range(10):
                a = rot + i * math.pi / 5
                r = s if i % 2 == 0 else s * 0.45
                pts.append((x + math.cos(a) * r, y + math.sin(a) * r))
            arcade.draw_polygon_filled(pts, col)
        elif kind == "stroke":
            length = s * 4
            pts = []
            for i in range(8):
                t = i / 7
                px = x + math.cos(rot) * length * t + math.sin(rot + t * 6) * s * 0.4
                py = y + math.sin(rot) * length * t + math.cos(rot + t * 6) * s * 0.4
                pts.append((px, py))
            for i in range(len(pts) - 1):
                arcade.draw_line(pts[i][0], pts[i][1],
                                 pts[i + 1][0], pts[i + 1][1],
                                 col, max(2, int(s * 0.6)))
        elif kind == "splash":
            for _ in range(8):
                ang = random.uniform(0, math.tau)
                r = random.uniform(0, s * 1.5)
                arcade.draw_circle_filled(
                    x + math.cos(ang) * r, y + math.sin(ang) * r,
                    s * random.uniform(0.15, 0.4), col
                )

    def _add_stroke(self, x, y):
        kind = BRUSHES[self.brush_idx]
        color = PALETTE2[self.color_idx]
        size = self.brush_size * random.uniform(0.85, 1.15)
        rot = random.uniform(0, math.tau)
        stroke = {"kind": kind, "x": x, "y": y, "size": size, "color": color, "rot": rot}
        self.strokes.append(stroke)
        self.stroke_count += 1

        if self.symmetry:
            cx = (CANVAS_X1 + CANVAS_X2) / 2
            cy = (CANVAS_Y1 + CANVAS_Y2) / 2
            mirrored = [
                {"kind": kind, "x": cx + (cx - x), "y": y, "size": size, "color": color, "rot": -rot},
                {"kind": kind, "x": x, "y": cy + (cy - y), "size": size, "color": color, "rot": -rot},
                {"kind": kind, "x": cx + (cx - x), "y": cy + (cy - y), "size": size, "color": color, "rot": rot},
            ]
            for m in mirrored:
                self.strokes.append(m)
                self.stroke_count += 1

        for _ in range(6):
            self.particles.append(Particle3(x, y, color))

    def _start_line(self, x, y):
        color = PALETTE2[self.color_idx]
        self.current_line = {
            "kind": "line",
            "points": [(x, y)],
            "color": color,
            "width": self.brush_size,
        }
        self.strokes.append(self.current_line)
        self.drawing = True

    def _continue_line(self, x, y):
        if self.current_line is None:
            return
        last = self.current_line["points"][-1]
        if math.hypot(x - last[0], y - last[1]) > 3:
            self.current_line["points"].append((x, y))
            for _ in range(2):
                self.particles.append(Particle3(x, y, self.current_line["color"]))

    def _end_line(self):
        if self.current_line is not None:
            self.stroke_count += 1
            if self.symmetry:
                cx = (CANVAS_X1 + CANVAS_X2) / 2
                cy = (CANVAS_Y1 + CANVAS_Y2) / 2
                pts = self.current_line["points"]
                mirrored = [
                    [(cx + (cx - px), py) for (px, py) in pts],
                    [(px, cy + (cy - py)) for (px, py) in pts],
                    [(cx + (cx - px), cy + (cy - py)) for (px, py) in pts],
                ]
                for m in mirrored:
                    self.strokes.append({
                        "kind": "line",
                        "points": m,
                        "color": self.current_line["color"],
                        "width": self.current_line["width"],
                    })
                    self.stroke_count += 1
        self.current_line = None
        self.drawing = False

    def _cancel_line(self):
        if self.current_line is not None and self.current_line in self.strokes:
            self.strokes.remove(self.current_line)
        self.current_line = None
        self.drawing = False

    def on_draw(self):
        self.clear()

        for i in range(30):
            t = i / 30
            r = int(20 + 40 * t)
            g = int(15 + 35 * t)
            b = int(40 + 70 * t)
            arcade.draw_lbwh_rectangle_filled(
                0, i * SCREEN_HEIGHT / 30,
                SCREEN_WIDTH, SCREEN_HEIGHT / 30 + 1,
                (r, g, b)
            )

        arcade.draw_lrbt_rectangle_filled(CANVAS_X1, CANVAS_X2, CANVAS_Y1, CANVAS_Y2, (245, 240, 230))
        arcade.draw_lrbt_rectangle_outline(CANVAS_X1, CANVAS_X2, CANVAS_Y1, CANVAS_Y2,
                                           (255, 215, 150), 3)
        arcade.draw_lrbt_rectangle_outline(CANVAS_X1 + 6, CANVAS_X2 - 6,
                                           CANVAS_Y1 + 6, CANVAS_Y2 - 6,
                                           (200, 170, 120), 1)

        for st in self.strokes:
            self._draw_stroke(st)

        for p in self.particles:
            p.draw()

        if self._in_canvas(self.mouse_x, self.mouse_y):
            col = PALETTE2[self.color_idx]
            if self.mode == MODE_DRAW:
                arcade.draw_circle_filled(self.mouse_x, self.mouse_y,
                                          self.brush_size / 2, (*col, 200))
            else:
                arcade.draw_circle_outline(self.mouse_x, self.mouse_y, self.brush_size,
                                           (*col, 200), 2)

        arcade.draw_lrbt_rectangle_filled(0, CANVAS_X1 - 10, 0, SCREEN_HEIGHT, (40, 30, 50))
        arcade.draw_lrbt_rectangle_outline(CANVAS_X1 - 10, CANVAS_X1 - 4, 0, SCREEN_HEIGHT,
                                           (255, 200, 140), 2)
        arcade.draw_text("Палитра", 12, SCREEN_HEIGHT - 30,
                         (255, 220, 160), 16, font_name="Arial", bold=True)

        self.palette_rects = []
        for i, col in enumerate(PALETTE2):
            col_x = 14 + (i % 2) * 74
            row = i // 2
            col_y = SCREEN_HEIGHT - 80 - row * 60
            selected = (i == self.color_idx)
            arcade.draw_circle_filled(col_x + 30, col_y + 30, 24, col)
            arcade.draw_circle_outline(col_x + 30, col_y + 30, 26,
                                       (255, 255, 255) if selected else (120, 100, 120),
                                       4 if selected else 1)
            self.palette_rects.append((col_x, col_x + 60, col_y, col_y + 60, i))

        arcade.draw_text("Кисти", 12, 300, (255, 220, 160), 16, font_name="Arial", bold=True)
        self.brush_rects = []
        for i, name in enumerate(BRUSH_NAMES):
            by = 260 - i * 44
            selected = (i == self.brush_idx)
            arcade.draw_lrbt_rectangle_filled(12, 160, by, by + 36,
                                              (90, 70, 110) if not selected else (160, 120, 90))
            arcade.draw_lrbt_rectangle_outline(12, 160, by, by + 36,
                                               (255, 220, 160), 3 if selected else 1)
            arcade.draw_text(f"{i + 1}. {name}", 20, by + 18,
                             (255, 240, 220), 12,
                             anchor_y="center", font_name="Arial",
                             bold=selected)
            self.brush_rects.append((12, 160, by, by + 36, i))

        mode_name = "Штамп" if self.mode == MODE_STAMP else "Рисование"
        arcade.draw_lrbt_rectangle_filled(12, 160, 60, 96, (90, 70, 110))
        arcade.draw_lrbt_rectangle_outline(12, 160, 60, 96, (255, 220, 160), 2)
        arcade.draw_text(f"M — режим: {mode_name}", 20, 78,
                         (255, 240, 220), 12,
                         anchor_y="center", font_name="Arial", bold=True)

        arcade.draw_text(f"Размер: {self.brush_size}", 12, 40, (255, 220, 160), 14,
                         font_name="Arial", bold=True)
        slider_x1, slider_x2 = 12, 160
        arcade.draw_lrbt_rectangle_filled(slider_x1, slider_x2, 22, 30, (60, 40, 80))
        t = (self.brush_size - 6) / 44
        arcade.draw_lrbt_rectangle_filled(slider_x1, slider_x1 + (slider_x2 - slider_x1) * t,
                                          22, 30, (255, 200, 140))
        arcade.draw_circle_filled(slider_x1 + (slider_x2 - slider_x1) * t, 26, 8,
                                  (255, 240, 220))

        arcade.draw_text("ЛКМ — рисовать/штамп, колесо — размер, 1-5 — кисть, M — режим, S — симметрия",
                         CANVAS_X1 + 10, 40, (255, 255, 255, 200), 12,
                         font_name="Arial")
        arcade.draw_text(f"Мазков: {self.stroke_count}",
                         CANVAS_X2 - 10, 40, (255, 255, 255, 200), 12,
                         anchor_x="right", font_name="Arial")
        arcade.draw_text("C — очистить, R — случайная",
                         CANVAS_X1 + 10, 20, (255, 255, 255, 160), 11,
                         font_name="Arial")

        if self.message_t > 0:
            a = int(255 * min(1.0, self.message_t))
            arcade.draw_text(self.message, SCREEN_WIDTH // 2, 80,
                             (255, 240, 200, a), 20,
                             anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)

    def _in_canvas(self, x, y):
        return CANVAS_X1 <= x <= CANVAS_X2 and CANVAS_Y1 <= y <= CANVAS_Y2

    def on_update(self, dt):
        self.t += dt
        if self.message_t > 0:
            self.message_t -= dt
        for p in self.particles:
            p.update(dt)
        self.particles = [p for p in self.particles if p.life > 0]

    def on_mouse_motion(self, x, y, dx, dy):
        self.mouse_x = x
        self.mouse_y = y
        self.hover_color = None
        self.hover_brush = None
        for (x1, x2, y1, y2, idx) in self.palette_rects:
            if x1 <= x <= x2 and y1 <= y <= y2:
                self.hover_color = idx
                break
        for (x1, x2, y1, y2, idx) in self.brush_rects:
            if x1 <= x <= x2 and y1 <= y <= y2:
                self.hover_brush = idx
                break
        if self.drawing and self.mouse_down and self.mode == MODE_DRAW and self._in_canvas(x, y):
            self._continue_line(x, y)

    def on_mouse_press(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT:
            return
        self.mouse_down = True

        for (x1, x2, y1, y2, idx) in self.palette_rects:
            if x1 <= x <= x2 and y1 <= y <= y2:
                self.color_idx = idx
                self.message = "Цвет выбран"
                self.message_t = 1.0
                return
        for (x1, x2, y1, y2, idx) in self.brush_rects:
            if x1 <= x <= x2 and y1 <= y <= y2:
                self.brush_idx = idx
                self.message = f"Кисть: {BRUSH_NAMES[idx]}"
                self.message_t = 1.0
                return

        if not self._in_canvas(x, y):
            return

        if self.mode == MODE_DRAW:
            self._start_line(x, y)
        else:
            self._add_stroke(x, y)

    def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):
        if not (buttons & arcade.MOUSE_BUTTON_LEFT):
            return
        if self.mode == MODE_DRAW:
            if self.drawing and self.mouse_down and self._in_canvas(x, y):
                self._continue_line(x, y)
        else:
            if self._in_canvas(x, y):
                if not self.strokes:
                    self._add_stroke(x, y)
                else:
                    last = self.strokes[-1]
                    lx = last.get("x", 0)
                    ly = last.get("y", 0)
                    if abs(lx - x) > self.brush_size * 0.6 or abs(ly - y) > self.brush_size * 0.6:
                        self._add_stroke(x, y)

    def on_mouse_release(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT:
            return
        self.mouse_down = False
        if self.mode == MODE_DRAW:
            self._end_line()
        self.drawing = False

    def on_mouse_scroll(self, x, y, scroll_x, scroll_y):
        self.brush_size = max(6, min(50, self.brush_size + int(scroll_y) * 3))

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(NewYearView())
        elif key in (arcade.key.KEY_1, arcade.key.NUM_1):
            self.brush_idx = 0
        elif key in (arcade.key.KEY_2, arcade.key.NUM_2):
            self.brush_idx = 1
        elif key in (arcade.key.KEY_3, arcade.key.NUM_3):
            self.brush_idx = 2
        elif key in (arcade.key.KEY_4, arcade.key.NUM_4):
            self.brush_idx = 3
        elif key in (arcade.key.KEY_5, arcade.key.NUM_5):
            self.brush_idx = 4
        elif key == arcade.key.M:
            if self.drawing:
                self._cancel_line()
            self.mode = MODE_DRAW if self.mode == MODE_STAMP else MODE_STAMP
            self.drawing = False
            self.mouse_down = False
            self.message = "Режим: " + ("Рисование" if self.mode == MODE_DRAW else "Штамп")
            self.message_t = 1.2
        elif key == arcade.key.S:
            self.symmetry = not self.symmetry
            self.message = f"Симметрия: {'вкл' if self.symmetry else 'выкл'}"
            self.message_t = 1.2
        elif key == arcade.key.C:
            self.strokes = []
            self.stroke_count = 0
            self.current_line = None
            self.drawing = False
            self.message = "Холст очищен"
            self.message_t = 1.2
        elif key == arcade.key.R:
            self._random_painting()
        elif key == arcade.key.BRACKETLEFT:
            self.brush_size = max(6, self.brush_size - 3)
        elif key == arcade.key.BRACKETRIGHT:
            self.brush_size = min(50, self.brush_size + 3)

    def _random_painting(self):
        self.strokes = []
        self.stroke_count = 0
        for _ in range(40):
            x = random.uniform(CANVAS_X1 + 30, CANVAS_X2 - 30)
            y = random.uniform(CANVAS_Y1 + 30, CANVAS_Y2 - 30)
            kind = random.choice(BRUSHES)
            color = random.choice(PALETTE2)
            size = random.uniform(10, 34)
            rot = random.uniform(0, math.tau)
            self.strokes.append({"kind": kind, "x": x, "y": y, "size": size,
                                 "color": color, "rot": rot})
            self.stroke_count += 1
        self.message = "Случайная картина!"
        self.message_t = 1.5


# ===================== СТАРТОВЫЙ ЭКРАН =====================

class CuteCat:
    def __init__(self, x, y, scale=1.0):
        self.x = x
        self.y = y
        self.scale = scale
        self.t = 0.0
        self.blink_timer = 0.0
        self.blink = 1.0
        self.pet_happy = 0.0
        self.hearts = []

    def pet(self):
        self.pet_happy = 1.0
        for _ in range(5):
            self.hearts.append({
                "x": self.x + random.uniform(-30, 30),
                "y": self.y + 80 * self.scale,
                "vy": random.uniform(60, 120),
                "vx": random.uniform(-30, 30),
                "life": random.uniform(0.6, 1.2),
                "max_life": 1.2,
                "size": random.uniform(6, 12),
                "color": random.choice([
                    (255, 150, 180), (255, 200, 220), (255, 120, 150)
                ])
            })

    def contains(self, x, y):
        return (abs(x - self.x) < 70 * self.scale and
                abs(y - self.y) < 90 * self.scale)

    def update(self, dt):
        self.t += dt
        self.blink_timer += dt
        if self.blink_timer > 3.5:
            self.blink_timer = 0
            self.blink = 0.1
        else:
            self.blink = min(1.0, self.blink + dt * 8)

        if self.pet_happy > 0:
            self.pet_happy = max(0.0, self.pet_happy - dt * 1.5)

        for h in self.hearts:
            h["x"] += h["vx"] * dt
            h["y"] += h["vy"] * dt
            h["life"] -= dt
        self.hearts = [h for h in self.hearts if h["life"] > 0]

    def draw(self):
        s = self.scale
        x, y = self.x, self.y
        t = self.t

        tail_wave = math.sin(t * 3) * 20
        arcade.draw_line(x + 50 * s, y - 20 * s,
                         x + 110 * s, y - 40 * s + tail_wave,
                         (255, 160, 100), max(2, int(12 * s)))
        arcade.draw_circle_filled(x + 110 * s, y - 40 * s + tail_wave,
                                  8 * s, (255, 200, 150))

        arcade.draw_ellipse_filled(x, y, 100 * s, 90 * s, (255, 170, 100))
        arcade.draw_ellipse_filled(x, y - 10 * s, 70 * s, 60 * s, (255, 200, 150))

        arcade.draw_ellipse_filled(x - 35 * s, y - 35 * s, 40 * s, 22 * s, (255, 200, 150))
        arcade.draw_ellipse_filled(x + 35 * s, y - 35 * s, 40 * s, 22 * s, (255, 200, 150))
        for dx in (-35, 35):
            arcade.draw_circle_filled(x + dx * s, y - 35 * s, 4 * s, (255, 150, 180))

        head_y = y + 50 * s + math.sin(t * 2) * 2
        arcade.draw_circle_filled(x, head_y, 55 * s, (255, 170, 100))

        arcade.draw_triangle_filled(
            x - 50 * s, head_y + 10 * s,
            x - 20 * s, head_y + 10 * s,
            x - 40 * s, head_y + 60 * s,
            (255, 170, 100)
        )
        arcade.draw_triangle_filled(
            x + 50 * s, head_y + 10 * s,
            x + 20 * s, head_y + 10 * s,
            x + 40 * s, head_y + 60 * s,
            (255, 170, 100)
        )
        arcade.draw_triangle_filled(
            x - 45 * s, head_y + 15 * s,
            x - 25 * s, head_y + 15 * s,
            x - 38 * s, head_y + 50 * s,
            (255, 200, 220)
        )
        arcade.draw_triangle_filled(
            x + 45 * s, head_y + 15 * s,
            x + 25 * s, head_y + 15 * s,
            x + 38 * s, head_y + 50 * s,
            (255, 200, 220)
        )

        eye_h = max(2, 16 * self.blink * s)
        arcade.draw_ellipse_filled(x - 20 * s, head_y, 18 * s, eye_h, (40, 20, 30))
        arcade.draw_ellipse_filled(x + 20 * s, head_y, 18 * s, eye_h, (40, 20, 30))
        if self.blink > 0.5:
            arcade.draw_circle_filled(x - 23 * s, head_y + 5 * s, 4 * s, arcade.color.WHITE)
            arcade.draw_circle_filled(x + 17 * s, head_y + 5 * s, 4 * s, arcade.color.WHITE)

        arcade.draw_triangle_filled(
            x - 6 * s, head_y - 8 * s,
            x + 6 * s, head_y - 8 * s,
            x, head_y - 14 * s,
            (255, 120, 150)
        )

        if self.pet_happy > 0.3:
            arcade.draw_ellipse_filled(x, head_y - 22 * s, 18 * s, 12 * s, (255, 100, 130))
        else:
            arcade.draw_arc_outline(x - 8 * s, head_y - 16 * s, 10 * s, 8 * s,
                                    (200, 100, 100), 200, 340, max(1, int(2 * s)))
            arcade.draw_arc_outline(x + 8 * s, head_y - 16 * s, 10 * s, 8 * s,
                                    (200, 100, 100), 200, 340, max(1, int(2 * s)))

        for dx in (-1, 1):
            for dy in (-1, 0, 1):
                arcade.draw_line(
                    x + dx * 25 * s, head_y - 10 * s + dy * 6 * s,
                    x + dx * 55 * s, head_y - 10 * s + dy * 12 * s,
                    (255, 220, 200), max(1, int(2 * s))
                )

        arcade.draw_circle_filled(x - 35 * s, head_y - 8 * s, 8 * s, (255, 180, 190, 180))
        arcade.draw_circle_filled(x + 35 * s, head_y - 8 * s, 8 * s, (255, 180, 190, 180))

        for h in self.hearts:
            k = h["life"] / h["max_life"]
            ss = h["size"] * k
            c = (*h["color"], int(255 * k))
            arcade.draw_circle_filled(h["x"] - ss * 0.5, h["y"] + ss * 0.3, ss * 0.6, c)
            arcade.draw_circle_filled(h["x"] + ss * 0.5, h["y"] + ss * 0.3, ss * 0.6, c)
            arcade.draw_triangle_filled(
                h["x"] - ss * 1.05, h["y"] + ss * 0.1,
                h["x"] + ss * 1.05, h["y"] + ss * 0.1,
                h["x"], h["y"] - ss * 1.1, c
            )

        if self.pet_happy > 0:
            alpha = int(255 * self.pet_happy)
            arcade.draw_text("Мур-мяу!", x, y + 130 * s,
                             (255, 255, 255, alpha), 22,
                             anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)


class StartParticle:
    def __init__(self, kind="spark"):
        self.kind = kind
        self.x = random.uniform(0, SCREEN_WIDTH)
        self.y = random.uniform(-50, SCREEN_HEIGHT)
        self.size = random.uniform(4, 10) if kind != "spark" else random.uniform(1, 3)
        self.speed = random.uniform(20, 70)
        self.phase = random.uniform(0, 2 * math.pi)
        self.color = random.choice([
            (255, 230, 120), (255, 180, 220), (180, 220, 255),
            (255, 255, 255), (200, 255, 220), (255, 160, 180)
        ])

    def update(self, dt):
        self.y += self.speed * dt
        self.phase += dt * 2
        if self.y > SCREEN_HEIGHT + 30:
            self.y = -30
            self.x = random.uniform(0, SCREEN_WIDTH)

    def draw(self):
        if self.kind == "spark":
            pulse = 0.5 + 0.5 * math.sin(self.phase * 3)
            arcade.draw_circle_filled(self.x, self.y, self.size * pulse,
                                      (*self.color, int(200 * pulse)))
        elif self.kind == "snow":
            r = self.size
            for i in range(6):
                a = self.phase + i * math.pi / 3
                arcade.draw_line(self.x, self.y,
                                 self.x + math.cos(a) * r,
                                 self.y + math.sin(a) * r,
                                 (*self.color, 200), 2)
        elif self.kind == "heart":
            s = self.size
            c = (*self.color, 200)
            arcade.draw_circle_filled(self.x - s * 0.5, self.y + s * 0.3, s * 0.6, c)
            arcade.draw_circle_filled(self.x + s * 0.5, self.y + s * 0.3, s * 0.6, c)
            arcade.draw_triangle_filled(
                self.x - s * 1.05, self.y + s * 0.1,
                self.x + s * 1.05, self.y + s * 0.1,
                self.x, self.y - s * 1.1, c
            )


TILE_SCALING = 1.0
SPEED = 4
CAMERA_LERP = 0.12
DEAD_ZONE_W = int(SCREEN_WIDTH * 0.1)
DEAD_ZONE_H = int(SCREEN_HEIGHT * 0.1)
LIGHT_RADIUS = 200
SNOWFLAKE_COUNT = 160
ANIMATION_SPEED = 0.08


class FaceDirection(enum.Enum):
    LEFT = 0
    RIGHT = 1


class Penguin(arcade.Sprite):
    def __init__(self):
        super().__init__()
        self.animation_pin = [
            arcade.load_texture(f"item{i}.png") for i in range(11)
        ]
        self.texture = self.animation_pin[10]
        self.scale = 0.5
        self.speed = SPEED
        self.is_walking = False
        self.face_direction = FaceDirection.RIGHT
        self.animation_frame = 10
        self.animation_timer = 0

    def update(self, delta_time, keys_pressed):
        dx = 0
        dy = 0

        if arcade.key.LEFT in keys_pressed or arcade.key.A in keys_pressed:
            dx = -1
            self.face_direction = FaceDirection.LEFT
        elif arcade.key.RIGHT in keys_pressed or arcade.key.D in keys_pressed:
            dx = 1
            self.face_direction = FaceDirection.RIGHT

        if arcade.key.UP in keys_pressed or arcade.key.W in keys_pressed:
            dy = 1
        elif arcade.key.DOWN in keys_pressed or arcade.key.S in keys_pressed:
            dy = -1

        if dx != 0 and dy != 0:
            dx *= 0.7071
            dy *= 0.7071

        self.change_x = dx * self.speed
        self.change_y = dy * self.speed
        self.is_walking = dx != 0 or dy != 0

    def update_animation(self, delta_time: float = 1 / 60):
        if self.is_walking:
            self.animation_timer += delta_time
            if self.animation_timer >= ANIMATION_SPEED:
                self.animation_timer = 0
                self.animation_frame = (self.animation_frame + 1) % len(self.animation_pin)
            frame = self.animation_pin[self.animation_frame]
        else:
            self.animation_frame = 10
            frame = self.animation_pin[10]

        if self.face_direction == FaceDirection.LEFT:
            self.texture = frame.flip_horizontally()
        else:
            self.texture = frame


class Snowflake2:
    def __init__(self):
        self.reset()
        self.y = random.uniform(0, SCREEN_HEIGHT)

    def reset(self):
        self.x = random.uniform(0, SCREEN_WIDTH)
        self.y = SCREEN_HEIGHT + random.uniform(0, 50)
        self.radius = random.uniform(1.2, 3.5)
        self.fall_speed = random.uniform(30.0, 110.0)
        self.drift = random.uniform(-20.0, 20.0)
        self.phase = random.uniform(0, math.tau)
        self.alpha = random.randint(120, 255)

    def update(self, delta_time):
        self.y -= self.fall_speed * delta_time
        self.phase += delta_time * 2
        self.x += (self.drift + math.sin(self.phase) * 20) * delta_time
        if self.y < -10:
            self.reset()
        if self.x < -10:
            self.x = SCREEN_WIDTH + 10
        elif self.x > SCREEN_WIDTH + 10:
            self.x = -10

    def draw(self):
        arcade.draw_circle_filled(self.x, self.y, self.radius, (255, 255, 255, self.alpha))


class Labirint(arcade.View):
    def __init__(self):
        super().__init__()
        arcade.set_background_color(arcade.color.DARK_SLATE_GRAY)
        self.player_list = arcade.SpriteList()
        self.wall_list = arcade.SpriteList()
        self.chest_list = arcade.SpriteList()
        self.boom_list = arcade.SpriteList()
        self.exit_list = arcade.SpriteList()
        self.collision_list = arcade.SpriteList()
        self.camera = None
        self.screen_camera = None  # ← добавили
        self.physics_engine = None
        self.score = 0
        self.win = False
        self.start_x = 0
        self.start_y = 0
        self.snowflakes = []
        self.player_sprite = None
        self.keys_pressed = set()
        self.shake_timer = 0.0
        self.shake_offset_x = 0.0
        self.shake_offset_y = 0.0

    def setup(self):
        tile_map = arcade.load_tilemap("present_map.tmx", scaling=TILE_SCALING)
        self.wall_list = tile_map.sprite_lists["walls"]
        self.chest_list = tile_map.sprite_lists["chests"]
        self.boom_list = tile_map.sprite_lists["boom"]
        self.exit_list = tile_map.sprite_lists["exit"]
        self.collision_list = tile_map.sprite_lists["collision"]

        self.world_width = tile_map.width * tile_map.tile_width * TILE_SCALING
        self.world_height = tile_map.height * tile_map.tile_height * TILE_SCALING

        self.start_x = 1 * 70 + 35
        self.start_y = 1 * 70 + 35

        self.player_sprite = Penguin()
        self.player_sprite.center_x = self.start_x
        self.player_sprite.center_y = self.start_y
        self.player_list.append(self.player_sprite)

        self.camera = arcade.camera.Camera2D()
        self.screen_camera = arcade.camera.Camera2D()  # ← добавили
        self.screen_camera.position = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

        self.physics_engine = arcade.PhysicsEngineSimple(
            self.player_sprite, self.collision_list
        )

        self.keys_pressed = set()
        self.snowflakes = [Snowflake2() for _ in range(SNOWFLAKE_COUNT)]

    def on_draw(self):
        self.clear()

        self.camera.use()
        self.wall_list.draw()
        self.exit_list.draw()
        self.chest_list.draw()
        self.boom_list.draw()
        self.player_list.draw()

        self.screen_camera.use()  # ← было self.default_camera.use()

        sx = self.player_sprite.center_x - self.camera.position[0] + SCREEN_WIDTH / 2
        sy = self.player_sprite.center_y - self.camera.position[1] + SCREEN_HEIGHT / 2

        left = sx - LIGHT_RADIUS
        right = sx + LIGHT_RADIUS
        bottom = sy - LIGHT_RADIUS
        top = sy + LIGHT_RADIUS

        if top < SCREEN_HEIGHT:
            arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, top, SCREEN_HEIGHT, arcade.color.BLACK)
        if bottom > 0:
            arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, bottom, arcade.color.BLACK)
        if left > 0:
            arcade.draw_lrbt_rectangle_filled(0, left, 0, SCREEN_HEIGHT, arcade.color.BLACK)
        if right < SCREEN_WIDTH:
            arcade.draw_lrbt_rectangle_filled(right, SCREEN_WIDTH, 0, SCREEN_HEIGHT, arcade.color.BLACK)

        corner_radius = LIGHT_RADIUS * 0.7
        for cx, cy in (
                (left, bottom), (right, bottom), (left, top), (right, top)
        ):
            arcade.draw_circle_filled(cx, cy, corner_radius, arcade.color.BLACK)

        for flake in self.snowflakes:
            flake.draw()

        arcade.draw_lrbt_rectangle_filled(
            10, 170, SCREEN_HEIGHT - 50, SCREEN_HEIGHT - 10, (0, 0, 0, 150)
        )
        arcade.draw_lrbt_rectangle_outline(
            10, 170, SCREEN_HEIGHT - 50, SCREEN_HEIGHT - 10, arcade.color.WHITE, 2
        )
        arcade.draw_text(
            f"Score: {self.score}", 20, SCREEN_HEIGHT - 42,
            arcade.color.WHITE, 18, bold=True
        )

        if self.win:
            arcade.draw_lrbt_rectangle_filled(
                0, SCREEN_WIDTH, 0, SCREEN_HEIGHT, (0, 0, 0, 160)
            )
            arcade.draw_text(
                "ПОБЕДА!", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 20,
                arcade.color.GOLD, 48, anchor_x="center", bold=True
            )
            arcade.draw_text(
                f"Собрано сундуков: {self.score}", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 30,
                arcade.color.WHITE, 22, anchor_x="center"
            )

        arcade.draw_lrbt_rectangle_filled(
            10, 150, SCREEN_HEIGHT - 100, SCREEN_HEIGHT - 60,
            (60, 20, 80, 220)
        )
        arcade.draw_lrbt_rectangle_outline(
            10, 150, SCREEN_HEIGHT - 100, SCREEN_HEIGHT - 60,
            (255, 180, 220), 2
        )
        arcade.draw_text(
            "← Назад", 80, SCREEN_HEIGHT - 80,
            (255, 220, 240), 16,
            anchor_x="center", anchor_y="center",
            font_name="Arial", bold=True
        )

    def on_update(self, delta_time):
        if self.player_sprite is None or self.physics_engine is None:
            return

        for flake in self.snowflakes:
            flake.update(delta_time)

        if self.win:
            return

        self.player_sprite.update(delta_time, self.keys_pressed)
        self.physics_engine.update()
        self.player_sprite.update_animation()

        hit_chests = arcade.check_for_collision_with_list(
            self.player_sprite, self.chest_list
        )
        for c in hit_chests:
            c.remove_from_sprite_lists()
            self.score += 1
            self.shake_timer = 0.25

        if arcade.check_for_collision_with_list(self.player_sprite, self.boom_list):
            self.player_sprite.center_x = self.start_x
            self.player_sprite.center_y = self.start_y
            self.shake_timer = 0.35

        if arcade.check_for_collision_with_list(self.player_sprite, self.exit_list):
            self.win = True
            return

        cam_x, cam_y = self.camera.position
        dz_left = cam_x - DEAD_ZONE_W // 2
        dz_right = cam_x + DEAD_ZONE_W // 2
        dz_bottom = cam_y - DEAD_ZONE_H // 2
        dz_top = cam_y + DEAD_ZONE_H // 2

        px, py = self.player_sprite.center_x, self.player_sprite.center_y
        target_x, target_y = cam_x, cam_y

        if px < dz_left:
            target_x = px + DEAD_ZONE_W // 2
        elif px > dz_right:
            target_x = px - DEAD_ZONE_W // 2
        if py < dz_bottom:
            target_y = py + DEAD_ZONE_H // 2
        elif py > dz_top:
            target_y = py - DEAD_ZONE_H // 2

        half_w = self.camera.viewport_width / 2
        half_h = self.camera.viewport_height / 2
        target_x = max(half_w, min(self.world_width - half_w, target_x))
        target_y = max(half_h, min(self.world_height - half_h, target_y))

        smooth_x = (1 - CAMERA_LERP) * cam_x + CAMERA_LERP * target_x
        smooth_y = (1 - CAMERA_LERP) * cam_y + CAMERA_LERP * target_y

        if self.shake_timer > 0:
            self.shake_timer -= delta_time
            self.shake_offset_x = random.uniform(-8, 8)
            self.shake_offset_y = random.uniform(-8, 8)
        else:
            self.shake_offset_x = 0.0
            self.shake_offset_y = 0.0

        self.camera.position = (
            smooth_x + self.shake_offset_x,
            smooth_y + self.shake_offset_y,
        )

    def on_key_press(self, key, modifiers):
        self.keys_pressed.add(key)
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.window.winter)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            if 10 <= x <= 150 and SCREEN_HEIGHT - 100 <= y <= SCREEN_HEIGHT - 60:
                self.window.show_view(self.window.winter)

    def on_key_release(self, key, modifiers):
        self.keys_pressed.discard(key)


class StartView(arcade.View):
    def __init__(self):
        super().__init__()
        self.t = 0.0
        self.particles = []
        for _ in range(30):
            self.particles.append(StartParticle("spark"))
        for _ in range(14):
            self.particles.append(StartParticle("snow"))
        for _ in range(10):
            self.particles.append(StartParticle("heart"))
        self.cat = CuteCat(200, 150, scale=1.4)

    def on_show_view(self):
        arcade.set_background_color((20, 10, 45))

    def on_update(self, dt):
        self.t += dt
        for p in self.particles:
            p.update(dt)
        self.cat.update(dt)

    def on_draw(self):
        self.clear()

        for i in range(25):
            t = i / 25
            r = int(20 + 60 * t)
            g = int(10 + 30 * t)
            b = int(45 + 100 * t)
            arcade.draw_lbwh_rectangle_filled(0, i * SCREEN_HEIGHT / 25,
                                              SCREEN_WIDTH, SCREEN_HEIGHT / 25 + 1,
                                              (r, g, b))

        for i in range(4):
            ang = self.t * 0.3 + i * math.pi / 2
            px = SCREEN_WIDTH // 2 + math.cos(ang) * 600
            py = SCREEN_HEIGHT // 2 + math.sin(ang) * 400
            arcade.draw_circle_filled(px, py, 240, (100, 60, 180, 30))

        for p in self.particles:
            p.draw()

        self.cat.draw()

        cx = SCREEN_WIDTH // 2
        cy = SCREEN_HEIGHT // 2 - 20
        pulse = 1.0 + 0.04 * math.sin(self.t * 3)
        wobble = math.sin(self.t * 2) * 3
        s = 2.0 * pulse

        glow = 0.5 + 0.5 * math.sin(self.t * 2)
        arcade.draw_circle_filled(cx, cy, 320 * pulse,
                                  (255, 220, 150, int(40 + 40 * glow)))

        arcade.draw_ellipse_filled(cx, cy - 220 * s, 360 * s, 60 * s, (0, 0, 0, 80))

        box_w = 220 * s
        box_h = 180 * s
        arcade.draw_lbwh_rectangle_filled(cx - box_w / 2, cy - box_h / 2,
                                          box_w, box_h, (220, 60, 110))
        arcade.draw_lbwh_rectangle_filled(cx - box_w / 2, cy - box_h / 2,
                                          box_w * 0.3, box_h, (180, 40, 90, 120))

        lid_w = box_w + 36 * s
        lid_h = 48 * s
        arcade.draw_lbwh_rectangle_filled(cx - lid_w / 2, cy + box_h / 2 - lid_h * 0.3,
                                          lid_w, lid_h, (255, 200, 220))
        arcade.draw_lbwh_rectangle_filled(cx - lid_w / 2, cy + box_h / 2 - lid_h * 0.3,
                                          lid_w, lid_h * 0.4, (255, 230, 240, 160))

        arcade.draw_lbwh_rectangle_filled(cx - 17 * s, cy - box_h / 2,
                                          34 * s, box_h, (255, 220, 100))
        arcade.draw_lbwh_rectangle_filled(cx - lid_w / 2, cy + box_h / 2 - lid_h * 0.1,
                                          lid_w, lid_h * 0.5, (255, 220, 100, 180))

        bow_y = cy + box_h / 2 + 22 * s
        arcade.draw_circle_filled(cx - 34 * s, bow_y + wobble, 34 * s, (255, 220, 100))
        arcade.draw_circle_filled(cx + 34 * s, bow_y - wobble, 34 * s, (255, 220, 100))
        arcade.draw_circle_filled(cx - 34 * s, bow_y + wobble, 22 * s, (255, 240, 180))
        arcade.draw_circle_filled(cx + 34 * s, bow_y - wobble, 22 * s, (255, 240, 180))
        arcade.draw_circle_filled(cx, bow_y, 20 * s, (255, 250, 220))

        shine = (math.sin(self.t * 2) + 1) / 2
        arcade.draw_lbwh_rectangle_filled(cx - box_w / 2 + 14 * s, cy - box_h / 2 + 12 * s,
                                          18 * s, box_h - 24 * s,
                                          (255, 255, 255, int(40 + 40 * shine)))

        table_w = 720
        table_h = 110
        table_y = 140
        arcade.draw_lbwh_rectangle_filled(cx - table_w / 2, table_y,
                                          table_w, table_h, (255, 230, 240, 220))
        arcade.draw_lbwh_rectangle_outline(cx - table_w / 2, table_y,
                                           table_w, table_h, (255, 180, 220), 4)
        for (dx, dy) in [(-table_w / 2, 0), (table_w / 2 - 24, 0),
                         (-table_w / 2, table_h - 24), (table_w / 2 - 24, table_h - 24)]:
            arcade.draw_lbwh_rectangle_filled(cx + dx, table_y + dy, 24, 24,
                                              (255, 200, 220, 180))

        arcade.draw_text("Для Таи", cx, table_y + 72,
                         (220, 60, 120), 44, anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)

        pulse_t = 1.0 + 0.04 * math.sin(self.t * 3)
        arcade.draw_text("С Новым годом, лисёнок!",
                         cx, SCREEN_HEIGHT - 80,
                         (255, 240, 250), int(52 * pulse_t),
                         anchor_x="center", anchor_y="center",
                         font_name="Arial", bold=True)
        arcade.draw_text("Нажми на подарок, чтобы открыть",
                         cx, SCREEN_HEIGHT - 140,
                         (255, 210, 230), 24,
                         anchor_x="center", anchor_y="center",
                         font_name="Arial")

    def on_mouse_press(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT:
            return

        if self.cat.contains(x, y):
            self.cat.pet()
            if getattr(self.window, "cat_sound", None) is not None:
                arcade.play_sound(self.window.cat_sound, volume=0.7)
            return

        cx = SCREEN_WIDTH // 2
        cy = SCREEN_HEIGHT // 2 - 20
        if abs(x - cx) < 260 and abs(y - cy) < 260:
            if getattr(self.window, "present_sound", None) is not None:
                arcade.play_sound(self.window.present_sound, volume=0.7)
            self.window.show_view(self.window.winter)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER or key == arcade.key.SPACE:
            self.window.show_view(self.window.winter)


class MyWindow(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        self.winter = NewYearView()
        self.start = StartView()

        try:
            self.music = arcade.load_sound("new_year.mp3")
            self.music_player = arcade.play_sound(self.music, volume=0.4, loop=True)
        except Exception as e:
            print("Не удалось загрузить музыку new_year.mp3:", e)
            self.music = None

        try:
            self.ball_sound = arcade.load_sound("ball.mp3")
        except Exception as e:
            print("Не удалось загрузить звук ball.mp3:", e)
            self.ball_sound = None

        try:
            self.present_sound = arcade.load_sound("present.mp3")
        except Exception as e:
            print("Не удалось загрузить звук present.mp3:", e)
            self.present_sound = None

        try:
            self.heart_sound = arcade.load_sound("heart.mp3")
        except Exception as e:
            print("Не удалось загрузить звук heart.mp3:", e)
            self.heart_sound = None

        try:
            self.cat_sound = arcade.load_sound("cat.mp3")
        except Exception as e:
            print("Не удалось загрузить звук cat.mp3:", e)
            self.cat_sound = None

        try:
            self.santa_sound = arcade.load_sound("santa.mp3")
        except Exception as e:
            print("Не удалось загрузить звук santa.mp3:", e)
            self.santa_sound = None

        self.show_view(self.start)


SAVE_PATH = "rooms.json"
ROOMS_COUNT = 5

SOFA = "sofa"
ARMCHAIR = "armchair"
TABLE = "table"
CHAIR = "chair"
BED = "bed"
WARDROBE = "wardrobe"
RUG = "rug"
PLANT = "plant"
FLOWER = "flower"
PICTURE = "picture"
MIRROR = "mirror"
LAMP = "lamp"
FLOOR_LAMP = "floor_lamp"
CLOCK = "clock"
CAT = "cat"
DOG = "dog"
TV = "tv"
COMPUTER = "computer"
BOOKSHELF = "bookshelf"
BOOK_PILE = "book_pile"
CUSHION = "cushion"
TEDDY = "teddy"
FIREPLACE = "fireplace"
FISHBOWL = "fishbowl"
CACTUS = "cactus"
GUITAR = "guitar"
CURTAINS = "curtains"
CHANDELIER = "chandelier"

ITEM_NAMES = {
    SOFA: "Диван", ARMCHAIR: "Кресло", TABLE: "Стол", CHAIR: "Стул",
    BED: "Кровать", WARDROBE: "Шкаф", RUG: "Ковёр", PLANT: "Растение",
    FLOWER: "Цветок", PICTURE: "Картина", MIRROR: "Зеркало", LAMP: "Лампа",
    FLOOR_LAMP: "Торшер", CLOCK: "Часы", CAT: "Кот", DOG: "Пёс",
    TV: "Телевизор", COMPUTER: "Компьютер", BOOKSHELF: "Книжный шкаф",
    BOOK_PILE: "Стопка книг", CUSHION: "Подушка", TEDDY: "Мишка",
    FIREPLACE: "Камин", FISHBOWL: "Аквариум", CACTUS: "Кактус",
    GUITAR: "Гитара", CURTAINS: "Шторы", CHANDELIER: "Люстра",
}

ITEM_SIZES = {
    SOFA: (220, 90), ARMCHAIR: (110, 100), TABLE: (140, 70), CHAIR: (60, 110),
    BED: (240, 100), WARDROBE: (120, 200), RUG: (240, 140), PLANT: (70, 120),
    FLOWER: (50, 80), PICTURE: (110, 90), MIRROR: (90, 130), LAMP: (60, 120),
    FLOOR_LAMP: (60, 170), CLOCK: (70, 70), CAT: (110, 70), DOG: (120, 90),
    TV: (160, 110), COMPUTER: (130, 100), BOOKSHELF: (140, 200),
    BOOK_PILE: (90, 50), CUSHION: (70, 50), TEDDY: (80, 100),
    FIREPLACE: (200, 180), FISHBOWL: (90, 90), CACTUS: (60, 100),
    GUITAR: (60, 170), CURTAINS: (160, 220), CHANDELIER: (120, 90),
}

WALLPAPERS = [
    ("Бежевые", (240, 225, 200), (220, 200, 170)),
    ("Голубые", (200, 225, 245), (170, 200, 230)),
    ("Розовые", (250, 210, 230), (230, 180, 210)),
    ("Зелёные", (200, 235, 200), (170, 210, 170)),
    ("Сиреневые", (225, 210, 245), (200, 180, 230)),
]

FLOORS = [
    ("Дерево", (160, 110, 70), (130, 85, 50)),
    ("Плитка", (220, 220, 220), (190, 190, 190)),
    ("Ковролин", (120, 90, 140), (95, 70, 115)),
    ("Паркет", (190, 140, 80), (150, 100, 50)),
]

ROOM_TITLES = ["Гостиная", "Спальня", "Кабинет", "Детская", "Мастерская"]

# ---------- дефолтные интерьеры ----------
DEFAULT_ROOMS = [
    # 0 — Гостиная
    {
        "wallpaper": 0, "floor": 3,
        "placed": [
            (SOFA, 600, 220), (ARMCHAIR, 850, 230), (TABLE, 720, 170),
            (RUG, 700, 200), (FIREPLACE, 500, 220), (CHANDELIER, 700, 640),
            (PICTURE, 950, 540), (PLANT, 380, 240), (LAMP, 420, 230),
            (CLOCK, 1050, 560),
        ],
    },
    # 1 — Спальня
    {
        "wallpaper": 2, "floor": 0,
        "placed": [
            (BED, 600, 190), (WARDROBE, 950, 250), (FLOOR_LAMP, 400, 260),
            (RUG, 620, 190), (CUSHION, 520, 180), (TEDDY, 760, 200),
            (CURTAINS, 900, 480), (PICTURE, 450, 540), (PLANT, 1050, 240),
        ],
    },
    # 2 — Кабинет
    {
        "wallpaper": 4, "floor": 0,
        "placed": [
            (BOOKSHELF, 1000, 260), (BOOKSHELF, 880, 260),
            (TABLE, 600, 200), (CHAIR, 600, 150),
            (COMPUTER, 600, 230), (LAMP, 720, 250), (CLOCK, 480, 520),
            (PICTURE, 780, 540), (PLANT, 380, 240), (BOOK_PILE, 500, 160),
        ],
    },
    # 3 — Детская
    {
        "wallpaper": 1, "floor": 2,
        "placed": [
            (BED, 600, 190), (RUG, 650, 190), (TEDDY, 500, 190),
            (CUSHION, 750, 180), (TV, 950, 220), (GUITAR, 1050, 220),
            (FISHBOWL, 800, 230), (FLOWER, 420, 200), (CACTUS, 1120, 200),
            (CHANDELIER, 700, 640),
        ],
    },
    # 4 — Мастерская
    {
        "wallpaper": 3, "floor": 1,
        "placed": [
            (TABLE, 600, 220), (CHAIR, 600, 170), (BOOKSHELF, 900, 260),
            (LAMP, 700, 260), (FLOOR_LAMP, 420, 260), (CACTUS, 1050, 210),
            (FLOWER, 500, 210), (PICTURE, 800, 540), (BOOK_PILE, 480, 170),
            (GUITAR, 1150, 220),
        ],
    },
]

PALETTE_W = 190
ROOM_X1 = PALETTE_W
ROOM_X2 = SCREEN_WIDTH
ROOM_Y2 = SCREEN_HEIGHT
FLOOR_Y = 300

ITEM_ICON_SIZE = 40
PALETTE_COLS = 2
PALETTE_ROW_H = ITEM_ICON_SIZE + 26

ORDER = [SOFA, ARMCHAIR, TABLE, CHAIR, BED, WARDROBE, RUG, PLANT,
         FLOWER, CACTUS, PICTURE, MIRROR, CURTAINS, CHANDELIER,
         LAMP, FLOOR_LAMP, CLOCK, TV, COMPUTER, BOOKSHELF, BOOK_PILE,
         CUSHION, TEDDY, FIREPLACE, FISHBOWL, GUITAR, CAT, DOG]

AUTOSAVE_INTERVAL = 5.0


class PlacedItem:
    def __init__(self, kind, x, y):
        self.kind = kind
        self.x = x
        self.y = y
        self.t = random.uniform(0, 10)

    @property
    def w(self):
        return ITEM_SIZES[self.kind][0]

    @property
    def h(self):
        return ITEM_SIZES[self.kind][1]

    def contains(self, x, y):
        return (self.x - self.w / 2 <= x <= self.x + self.w / 2
                and self.y - self.h / 2 <= y <= self.y + self.h / 2)

    def update(self, dt):
        self.t += dt


class PaletteSlot:
    def __init__(self, kind, x, y):
        self.kind = kind
        self.x = x
        self.y = y
        self.size = ITEM_ICON_SIZE + 12

    def contains(self, x, y):
        return (self.x <= x <= self.x + self.size
                and self.y <= y <= self.y + self.size)


class Room:
    def __init__(self, title):
        self.title = title
        self.placed = []
        self.wallpaper_idx = 0
        self.floor_idx = 0

    def to_dict(self):
        return {
            "title": self.title,
            "wallpaper": self.wallpaper_idx,
            "floor": self.floor_idx,
            "placed": [{"kind": it.kind, "x": it.x, "y": it.y} for it in self.placed],
        }

    def from_dict(self, data):
        self.title = data.get("title", self.title)
        self.wallpaper_idx = data.get("wallpaper", 0)
        self.floor_idx = data.get("floor", 0)
        self.placed = [PlacedItem(p["kind"], p["x"], p["y"]) for p in data.get("placed", [])]

    def apply_default(self, default):
        self.wallpaper_idx = default["wallpaper"]
        self.floor_idx = default["floor"]
        self.placed = [PlacedItem(k, x, y) for (k, x, y) in default["placed"]]


class RoomGame(arcade.View):
    def __init__(self):
        super().__init__()
        self.t = 0.0
        self.door_rect = (1180, 1260, 80, 460)
        self.current_room = 0
        self.rooms = [Room(ROOM_TITLES[i]) for i in range(ROOMS_COUNT)]
        self.dragging_item = None
        self.drag_offset = (0, 0)
        self.selected_palette = None
        self.hover_palette = None
        self.wallpaper_buttons = []
        self.floor_buttons = []
        self.room_buttons = []
        self.message = ""
        self.message_t = 0.0
        self.palette_scroll = 0
        self.autosave_t = 0.0

        loaded = self.load_all()
        if not loaded:
            for i in range(ROOMS_COUNT):
                self.rooms[i].apply_default(DEFAULT_ROOMS[i])
            self.save_all()
        else:
            for i in range(ROOMS_COUNT):
                if not self.rooms[i].placed:
                    self.rooms[i].apply_default(DEFAULT_ROOMS[i])

    @property
    def room(self):
        return self.rooms[self.current_room]

    # ---------- сохранение ----------

    def save_all(self):
        data = {
            "current_room": self.current_room,
            "rooms": [r.to_dict() for r in self.rooms],
        }
        try:
            with open(SAVE_PATH, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False)
        except OSError:
            pass

    def load_all(self):
        if not os.path.exists(SAVE_PATH):
            return False
        try:
            with open(SAVE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, ValueError):
            return False
        rooms_data = data.get("rooms", [])
        for i, rd in enumerate(rooms_data):
            if i < ROOMS_COUNT:
                self.rooms[i].from_dict(rd)
        self.current_room = data.get("current_room", 0)
        if not (0 <= self.current_room < ROOMS_COUNT):
            self.current_room = 0
        return True

    def switch_room(self, idx):
        if idx == self.current_room:
            return
        if not (0 <= idx < ROOMS_COUNT):
            return
        self.save_all()
        self.current_room = idx
        self.dragging_item = None
        self.selected_palette = None
        self.message = f"Комната: {self.room.title}"
        self.message_t = 1.5

    def _palette_slots(self):
        slots = []
        for i, kind in enumerate(ORDER):
            col = i % PALETTE_COLS
            row = i // PALETTE_COLS
            x = 10 + col * (ITEM_ICON_SIZE + 22)
            y = SCREEN_HEIGHT - 60 - row * PALETTE_ROW_H - self.palette_scroll
            slots.append(PaletteSlot(kind, x, y))
        return slots

    # ---------- отрисовка ----------

    def draw_background(self):
        _, wall_main, wall_stripe = WALLPAPERS[self.room.wallpaper_idx]
        arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, FLOOR_Y, SCREEN_HEIGHT, wall_main)
        for i in range(0, SCREEN_WIDTH, 40):
            arcade.draw_lrbt_rectangle_filled(i, i + 20, FLOOR_Y, SCREEN_HEIGHT, wall_stripe)

        _, floor_main, floor_line = FLOORS[self.room.floor_idx]
        arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, FLOOR_Y, floor_main)
        if self.room.floor_idx in (0, 1):
            for i in range(0, SCREEN_WIDTH, 60):
                arcade.draw_lrbt_rectangle_filled(i, i + 4, 0, FLOOR_Y, floor_line)
            for j in range(0, FLOOR_Y, 60):
                arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, j, j + 4, floor_line)
        elif self.room.floor_idx == 3:
            for j in range(0, FLOOR_Y, 30):
                arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, j, j + 2, floor_line)

        arcade.draw_lrbt_rectangle_filled(850, 1050, 420, 620, (30, 40, 70))
        arcade.draw_lrbt_rectangle_outline(850, 1050, 420, 620, (120, 80, 40), 6)
        arcade.draw_line(950, 420, 950, 620, (120, 80, 40), 4)
        arcade.draw_line(850, 520, 1050, 520, (120, 80, 40), 4)
        for i in range(12):
            sx = 860 + (i * 37) % 180
            sy = 430 + (i * 53) % 180
            p = 0.5 + 0.5 * math.sin(self.t * 2 + i)
            arcade.draw_circle_filled(sx, sy, 1.5 + p, (255, 255, 220, int(180 + 60 * p)))
        arcade.draw_circle_filled(1010, 580, 22, (240, 240, 220))
        arcade.draw_circle_filled(1020, 586, 18, (30, 40, 70))

        arcade.draw_lrbt_rectangle_filled(1180, 1260, 80, 460, (140, 90, 50))
        arcade.draw_lrbt_rectangle_outline(1180, 1260, 80, 460, (90, 55, 30), 4)
        arcade.draw_circle_filled(1245, 270, 6, (255, 220, 80))

        for i in range(20):
            gx = ROOM_X1 + 40 + i * 55
            gy = 660 + math.sin(self.t * 2 + i * 0.4) * 6
            col = [(255, 100, 120), (255, 220, 100), (120, 220, 255),
                   (200, 140, 255), (140, 255, 180)][i % 5]
            arcade.draw_circle_filled(gx, gy, 6, col)
            arcade.draw_circle_filled(gx, gy, 12, (*col, 60))
            arcade.draw_line(gx, gy + 6, gx + 55, gy + 6, (50, 50, 50), 2)

        arcade.draw_text(self.room.title, ROOM_X1 + 24, SCREEN_HEIGHT - 40,
                         (60, 40, 30), 24, font_name="Arial", bold=True)

    def draw_item(self, kind, cx, cy, scale=1.0):
        s = scale
        if kind == SOFA:
            arcade.draw_lrbt_rectangle_filled(cx - 110 * s, cx + 110 * s, cy - 35 * s, cy + 20 * s, (200, 60, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 110 * s, cx + 110 * s, cy - 55 * s, cy - 35 * s, (160, 40, 40))
            arcade.draw_lrbt_rectangle_filled(cx - 110 * s, cx - 90 * s, cy - 35 * s, cy + 35 * s, (160, 40, 40))
            arcade.draw_lrbt_rectangle_filled(cx + 90 * s, cx + 110 * s, cy - 35 * s, cy + 35 * s, (160, 40, 40))
            arcade.draw_lrbt_rectangle_filled(cx - 90 * s, cx - 35 * s, cy - 35 * s, cy + 10 * s, (230, 90, 90))
            arcade.draw_lrbt_rectangle_filled(cx - 35 * s, cx + 35 * s, cy - 35 * s, cy + 10 * s, (230, 90, 90))
            arcade.draw_lrbt_rectangle_filled(cx + 35 * s, cx + 90 * s, cy - 35 * s, cy + 10 * s, (230, 90, 90))
        elif kind == ARMCHAIR:
            arcade.draw_lrbt_rectangle_filled(cx - 55 * s, cx + 55 * s, cy - 40 * s, cy + 20 * s, (60, 90, 160))
            arcade.draw_lrbt_rectangle_filled(cx - 55 * s, cx - 35 * s, cy - 40 * s, cy + 40 * s, (40, 70, 140))
            arcade.draw_lrbt_rectangle_filled(cx + 35 * s, cx + 55 * s, cy - 40 * s, cy + 40 * s, (40, 70, 140))
            arcade.draw_lrbt_rectangle_filled(cx - 35 * s, cx + 35 * s, cy - 40 * s, cy + 10 * s, (80, 110, 180))
        elif kind == TABLE:
            arcade.draw_lrbt_rectangle_filled(cx - 70 * s, cx + 70 * s, cy + 15 * s, cy + 35 * s, (140, 90, 50))
            arcade.draw_lrbt_rectangle_filled(cx - 60 * s, cx - 50 * s, cy - 30 * s, cy + 15 * s, (110, 70, 40))
            arcade.draw_lrbt_rectangle_filled(cx + 50 * s, cx + 60 * s, cy - 30 * s, cy + 15 * s, (110, 70, 40))
        elif kind == CHAIR:
            arcade.draw_lrbt_rectangle_filled(cx - 30 * s, cx + 30 * s, cy + 20 * s, cy + 55 * s, (150, 100, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 30 * s, cx + 30 * s, cy - 10 * s, cy + 25 * s, (180, 120, 70))
            arcade.draw_lrbt_rectangle_filled(cx - 25 * s, cx - 20 * s, cy - 55 * s, cy - 5 * s, (100, 60, 30))
            arcade.draw_lrbt_rectangle_filled(cx + 20 * s, cx + 25 * s, cy - 55 * s, cy - 5 * s, (100, 60, 30))
        elif kind == BED:
            arcade.draw_lrbt_rectangle_filled(cx - 120 * s, cx + 120 * s, cy - 30 * s, cy + 30 * s, (220, 220, 240))
            arcade.draw_lrbt_rectangle_filled(cx - 120 * s, cx + 120 * s, cy - 50 * s, cy - 30 * s, (150, 100, 70))
            arcade.draw_lrbt_rectangle_filled(cx - 120 * s, cx - 100 * s, cy - 30 * s, cy + 55 * s, (150, 100, 70))
            arcade.draw_circle_filled(cx - 80 * s, cy + 15 * s, 22 * s, (255, 255, 255))
            arcade.draw_lrbt_rectangle_filled(cx - 30 * s, cx + 120 * s, cy - 25 * s, cy + 25 * s, (240, 130, 150))
        elif kind == WARDROBE:
            arcade.draw_lrbt_rectangle_filled(cx - 60 * s, cx + 60 * s, cy - 100 * s, cy + 100 * s, (150, 100, 60))
            arcade.draw_lrbt_rectangle_outline(cx - 60 * s, cx + 60 * s, cy - 100 * s, cy + 100 * s, (100, 60, 30), 3)
            arcade.draw_line(cx, cy - 100 * s, cx, cy + 100 * s, (100, 60, 30), 3)
            arcade.draw_circle_filled(cx - 8 * s, cy, 4 * s, (255, 220, 100))
            arcade.draw_circle_filled(cx + 8 * s, cy, 4 * s, (255, 220, 100))
        elif kind == BOOKSHELF:
            arcade.draw_lrbt_rectangle_filled(cx - 70 * s, cx + 70 * s, cy - 100 * s, cy + 100 * s, (140, 90, 50))
            arcade.draw_lrbt_rectangle_outline(cx - 70 * s, cx + 70 * s, cy - 100 * s, cy + 100 * s, (90, 55, 30), 3)
            for shelf_y in (-70, -20, 30, 80):
                arcade.draw_lrbt_rectangle_filled(cx - 65 * s, cx + 65 * s, cy + shelf_y * s - 3 * s,
                                                  cy + shelf_y * s + 3 * s, (90, 55, 30))
                for i in range(8):
                    bx = cx - 60 * s + i * 15 * s
                    if random.random() < 0.85:
                        col = random.choice([(200, 60, 60), (60, 120, 200), (60, 160, 80),
                                             (200, 170, 60), (150, 80, 180), (240, 130, 60)])
                        arcade.draw_lrbt_rectangle_filled(bx, bx + 10 * s, cy + shelf_y * s + 3 * s,
                                                          cy + shelf_y * s + 22 * s, col)
        elif kind == RUG:
            arcade.draw_ellipse_filled(cx, cy, 240 * s, 140 * s, (200, 80, 100))
            arcade.draw_ellipse_filled(cx, cy, 200 * s, 110 * s, (240, 130, 150))
            arcade.draw_ellipse_filled(cx, cy, 160 * s, 80 * s, (200, 80, 100))
            arcade.draw_ellipse_filled(cx, cy, 120 * s, 55 * s, (240, 130, 150))
            arcade.draw_ellipse_filled(cx, cy, 80 * s, 35 * s, (200, 80, 100))
        elif kind == PLANT:
            arcade.draw_lrbt_rectangle_filled(cx - 25 * s, cx + 25 * s, cy - 60 * s, cy - 20 * s, (180, 90, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 30 * s, cx + 30 * s, cy - 20 * s, cy - 10 * s, (150, 70, 50))
            for ang in [-60, -30, 0, 30, 60]:
                rad = math.radians(ang)
                leaf_len = 70 * s
                ex = cx + math.sin(rad) * leaf_len
                ey = cy - 10 * s + math.cos(rad) * leaf_len
                arcade.draw_line(cx, cy - 10 * s, ex, ey, (40, 130, 60), int(6 * s))
                arcade.draw_ellipse_filled(ex, ey, 22 * s, 30 * s, (60, 170, 90), ang)
        elif kind == FLOWER:
            arcade.draw_lrbt_rectangle_filled(cx - 15 * s, cx + 15 * s, cy - 40 * s, cy, (180, 90, 60))
            arcade.draw_line(cx, cy, cx, cy + 30 * s, (40, 130, 60), int(4 * s))
            for i in range(6):
                a = i * math.tau / 6
                arcade.draw_circle_filled(cx + math.cos(a) * 12 * s, cy + 30 * s + math.sin(a) * 12 * s, 7 * s,
                                          (255, 100, 150))
            arcade.draw_circle_filled(cx, cy + 30 * s, 6 * s, (255, 220, 80))
        elif kind == CACTUS:
            arcade.draw_lrbt_rectangle_filled(cx - 20 * s, cx + 20 * s, cy - 50 * s, cy - 30 * s, (180, 90, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 12 * s, cx + 12 * s, cy - 30 * s, cy + 50 * s, (60, 150, 80))
            arcade.draw_lrbt_rectangle_filled(cx - 30 * s, cx - 12 * s, cy - 5 * s, cy + 20 * s, (60, 150, 80))
            arcade.draw_lrbt_rectangle_filled(cx + 12 * s, cx + 30 * s, cy - 15 * s, cy + 10 * s, (60, 150, 80))
            arcade.draw_line(cx, cy + 50 * s, cx, cy + 60 * s, (255, 80, 120), 2)
        elif kind == PICTURE:
            arcade.draw_lrbt_rectangle_filled(cx - 55 * s, cx + 55 * s, cy - 45 * s, cy + 45 * s, (200, 160, 80))
            arcade.draw_lrbt_rectangle_filled(cx - 45 * s, cx + 45 * s, cy - 35 * s, cy + 35 * s, (150, 200, 230))
            arcade.draw_circle_filled(cx + 20 * s, cy + 18 * s, 12 * s, (255, 220, 100))
            arcade.draw_polygon_filled([
                (cx - 45 * s, cy - 35 * s), (cx - 15 * s, cy),
                (cx + 10 * s, cy - 20 * s), (cx + 45 * s, cy - 35 * s)
            ], (100, 170, 100))
        elif kind == MIRROR:
            arcade.draw_lrbt_rectangle_filled(cx - 40 * s, cx + 40 * s, cy - 60 * s, cy + 60 * s, (180, 140, 80))
            arcade.draw_lrbt_rectangle_filled(cx - 32 * s, cx + 32 * s, cy - 52 * s, cy + 52 * s, (200, 225, 245))
            arcade.draw_lrbt_rectangle_filled(cx - 32 * s, cx - 16 * s, cy - 52 * s, cy + 52 * s, (230, 245, 255, 180))
            arcade.draw_lrbt_rectangle_filled(cx - 20 * s, cx + 30 * s, cy + 30 * s, cy + 52 * s, (230, 245, 255, 180))
        elif kind == CURTAINS:
            arcade.draw_lrbt_rectangle_filled(cx - 80 * s, cx + 80 * s, cy - 110 * s, cy - 100 * s, (120, 80, 40))
            for i in range(4):
                x = cx - 80 * s + i * 40 * s
                arcade.draw_lrbt_rectangle_filled(x, x + 30 * s, cy - 100 * s, cy + 110 * s,
                                                  (180, 120, 70) if i % 2 == 0 else (200, 140, 90))
        elif kind == CHANDELIER:
            arcade.draw_line(cx, cy + 60 * s, cx, cy + 90 * s, (90, 70, 60), int(3 * s))
            arcade.draw_ellipse_filled(cx, cy + 40 * s, 120 * s, 30 * s, (200, 160, 60))
            for i in range(5):
                a = i * math.tau / 5
                lx = cx + math.cos(a) * 45 * s
                ly = cy + 40 * s + math.sin(a) * 15 * s
                arcade.draw_circle_filled(lx, ly, 8 * s, (255, 220, 120))
                arcade.draw_circle_filled(lx, ly, 20 * s, (255, 220, 120, 50))
        elif kind == CLOCK:
            arcade.draw_circle_filled(cx, cy, 35 * s, (240, 240, 220))
            arcade.draw_circle_outline(cx, cy, 35 * s, (80, 60, 40), 3)
            hour = math.radians(360 * (self.t * 0.01 % 1))
            minute = math.radians(360 * (self.t * 0.1 % 1))
            arcade.draw_line(cx, cy, cx + math.sin(hour) * 18 * s, cy + math.cos(hour) * 18 * s, (40, 30, 20), 3)
            arcade.draw_line(cx, cy, cx + math.sin(minute) * 26 * s, cy + math.cos(minute) * 26 * s, (40, 30, 20), 2)
        elif kind == LAMP:
            arcade.draw_lrbt_rectangle_filled(cx - 4 * s, cx + 4 * s, cy - 60 * s, cy + 20 * s, (90, 70, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 20 * s, cx + 20 * s, cy - 70 * s, cy - 60 * s, (60, 40, 30))
            arcade.draw_triangle_filled(cx - 30 * s, cy + 20 * s, cx + 30 * s, cy + 20 * s, cx, cy + 60 * s,
                                        (255, 230, 150))
            arcade.draw_circle_filled(cx, cy + 30 * s, 40 * s, (255, 220, 120, 60))
        elif kind == FLOOR_LAMP:
            arcade.draw_lrbt_rectangle_filled(cx - 4 * s, cx + 4 * s, cy - 80 * s, cy + 30 * s, (90, 70, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 25 * s, cx + 25 * s, cy - 90 * s, cy - 80 * s, (60, 40, 30))
            arcade.draw_triangle_filled(cx - 35 * s, cy + 30 * s, cx + 35 * s, cy + 30 * s, cx, cy + 85 * s,
                                        (255, 230, 150))
            arcade.draw_circle_filled(cx, cy + 55 * s, 45 * s, (255, 220, 120, 60))
        elif kind == CAT:
            arcade.draw_ellipse_filled(cx, cy, 100 * s, 60 * s, (240, 170, 110))
            arcade.draw_ellipse_filled(cx - 40 * s, cy + 25 * s, 50 * s, 46 * s, (240, 170, 110))
            arcade.draw_triangle_filled(cx - 60 * s, cy + 45 * s, cx - 45 * s, cy + 45 * s, cx - 52 * s, cy + 70 * s,
                                        (240, 170, 110))
            arcade.draw_triangle_filled(cx - 35 * s, cy + 45 * s, cx - 20 * s, cy + 45 * s, cx - 27 * s, cy + 70 * s,
                                        (240, 170, 110))
            arcade.draw_circle_filled(cx - 45 * s, cy + 28 * s, 4 * s, (40, 30, 20))
            arcade.draw_circle_filled(cx - 30 * s, cy + 28 * s, 4 * s, (40, 30, 20))
            arcade.draw_circle_filled(cx - 37 * s, cy + 18 * s, 3 * s, (255, 150, 150))
        elif kind == DOG:
            arcade.draw_ellipse_filled(cx, cy, 110 * s, 70 * s, (160, 110, 70))
            arcade.draw_ellipse_filled(cx - 40 * s, cy + 30 * s, 55 * s, 50 * s, (160, 110, 70))
            arcade.draw_triangle_filled(cx - 62 * s, cy + 55 * s, cx - 42 * s, cy + 55 * s, cx - 52 * s, cy + 80 * s,
                                        (100, 70, 40))
            arcade.draw_triangle_filled(cx - 38 * s, cy + 55 * s, cx - 18 * s, cy + 55 * s, cx - 28 * s, cy + 80 * s,
                                        (100, 70, 40))
            arcade.draw_circle_filled(cx - 50 * s, cy + 32 * s, 4 * s, (30, 20, 10))
            arcade.draw_circle_filled(cx - 30 * s, cy + 32 * s, 4 * s, (30, 20, 10))
            arcade.draw_ellipse_filled(cx - 40 * s, cy + 18 * s, 20 * s, 14 * s, (220, 180, 150))
        elif kind == TEDDY:
            arcade.draw_circle_filled(cx, cy - 30 * s, 35 * s, (200, 150, 100))
            arcade.draw_circle_filled(cx, cy + 20 * s, 30 * s, (200, 150, 100))
            arcade.draw_circle_filled(cx - 30 * s, cy + 35 * s, 12 * s, (200, 150, 100))
            arcade.draw_circle_filled(cx + 30 * s, cy + 35 * s, 12 * s, (200, 150, 100))
            arcade.draw_circle_filled(cx - 10 * s, cy + 25 * s, 3 * s, (40, 30, 20))
            arcade.draw_circle_filled(cx + 10 * s, cy + 25 * s, 3 * s, (40, 30, 20))
            arcade.draw_circle_filled(cx, cy + 15 * s, 5 * s, (100, 60, 40))
            arcade.draw_ellipse_filled(cx, cy - 30 * s, 22 * s, 16 * s, (240, 220, 190))
        elif kind == TV:
            arcade.draw_lrbt_rectangle_filled(cx - 80 * s, cx + 80 * s, cy - 40 * s, cy + 40 * s, (30, 30, 40))
            arcade.draw_lrbt_rectangle_outline(cx - 80 * s, cx + 80 * s, cy - 40 * s, cy + 40 * s, (80, 80, 90), 3)
            arcade.draw_lrbt_rectangle_filled(cx - 72 * s, cx + 72 * s, cy - 32 * s, cy + 32 * s, (60, 80, 120))
            arcade.draw_lrbt_rectangle_filled(cx - 60 * s, cx - 30 * s, cy - 30 * s, cy + 30 * s, (120, 160, 220, 120))
            arcade.draw_lrbt_rectangle_filled(cx - 40 * s, cx + 40 * s, cy - 60 * s, cy - 55 * s, (60, 60, 70))
            arcade.draw_lrbt_rectangle_filled(cx - 15 * s, cx + 15 * s, cy - 70 * s, cy - 60 * s, (50, 50, 60))
        elif kind == COMPUTER:
            arcade.draw_lrbt_rectangle_filled(cx - 60 * s, cx + 60 * s, cy - 20 * s, cy + 40 * s, (30, 30, 40))
            arcade.draw_lrbt_rectangle_filled(cx - 52 * s, cx + 52 * s, cy - 14 * s, cy + 34 * s, (60, 140, 200))
            arcade.draw_lrbt_rectangle_filled(cx - 40 * s, cx + 40 * s, cy - 35 * s, cy - 20 * s, (80, 80, 90))
            arcade.draw_lrbt_rectangle_filled(cx - 10 * s, cx + 10 * s, cy - 60 * s, cy - 35 * s, (60, 60, 70))
            arcade.draw_lrbt_rectangle_filled(cx - 30 * s, cx + 30 * s, cy - 65 * s, cy - 60 * s, (60, 60, 70))
        elif kind == BOOK_PILE:
            for i in range(5):
                y = cy - 20 * s + i * 9 * s
                col = [(200, 60, 60), (60, 120, 200), (60, 160, 80), (200, 170, 60), (150, 80, 180)][i]
                arcade.draw_lrbt_rectangle_filled(cx - 40 * s + i * 3 * s, cx + 40 * s - i * 3 * s,
                                                  y, y + 7 * s, col)
                arcade.draw_lrbt_rectangle_outline(cx - 40 * s + i * 3 * s, cx + 40 * s - i * 3 * s,
                                                   y, y + 7 * s, (40, 30, 20), 1)
        elif kind == CUSHION:
            arcade.draw_ellipse_filled(cx, cy, 70 * s, 50 * s, (240, 130, 150))
            arcade.draw_ellipse_outline(cx, cy, 70 * s, 50 * s, (200, 90, 110), 3)
        elif kind == FIREPLACE:
            arcade.draw_lrbt_rectangle_filled(cx - 100 * s, cx + 100 * s, cy - 90 * s, cy + 40 * s, (120, 80, 60))
            arcade.draw_lrbt_rectangle_outline(cx - 100 * s, cx + 100 * s, cy - 90 * s, cy + 40 * s, (80, 50, 30), 4)
            arcade.draw_lrbt_rectangle_filled(cx - 80 * s, cx + 80 * s, cy - 90 * s, cy + 20 * s, (30, 20, 20))
            fl = 0.8 + 0.2 * math.sin(self.t * 9 + cx)
            arcade.draw_polygon_filled([
                (cx - 40 * s, cy - 90 * s), (cx - 20 * s, cy - 30 * s * fl),
                (cx, cy - 10 * s * fl), (cx + 20 * s, cy - 30 * s * fl),
                (cx + 40 * s, cy - 90 * s),
            ], (255, 140, 40))
            arcade.draw_polygon_filled([
                (cx - 25 * s, cy - 90 * s), (cx, cy - 30 * s * fl), (cx + 25 * s, cy - 90 * s),
            ], (255, 220, 80))
            arcade.draw_lrbt_rectangle_filled(cx - 100 * s, cx + 100 * s, cy + 40 * s, cy + 50 * s, (140, 90, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 50 * s, cx + 50 * s, cy + 50 * s, cy + 70 * s, (140, 90, 60))
        elif kind == FISHBOWL:
            arcade.draw_ellipse_filled(cx, cy - 20 * s, 80 * s, 60 * s, (180, 220, 240, 180))
            arcade.draw_ellipse_outline(cx, cy - 20 * s, 80 * s, 60 * s, (120, 160, 180), 3)
            arcade.draw_ellipse_filled(cx, cy - 45 * s, 70 * s, 20 * s, (200, 230, 245))
            for i in range(3):
                fx = cx - 20 * s + i * 20 * s
                fy = cy - 30 * s + math.sin(self.t * 3 + i) * 6 * s
                arcade.draw_ellipse_filled(fx, fy, 14 * s, 8 * s, (255, 140, 60))
                arcade.draw_triangle_filled(fx - 7 * s, fy, fx - 14 * s, fy + 5 * s, fx - 14 * s, fy - 5 * s,
                                            (255, 140, 60))
            arcade.draw_circle_filled(cx, cy - 55 * s, 3 * s, (255, 255, 255, 200))
            arcade.draw_circle_filled(cx - 10 * s, cy - 5 * s, 3 * s, (255, 255, 255, 200))
        elif kind == GUITAR:
            arcade.draw_ellipse_filled(cx, cy - 40 * s, 50 * s, 70 * s, (180, 110, 60))
            arcade.draw_ellipse_filled(cx, cy - 40 * s, 30 * s, 45 * s, (240, 220, 190))
            arcade.draw_circle_filled(cx, cy - 40 * s, 12 * s, (60, 40, 30))
            arcade.draw_lrbt_rectangle_filled(cx - 5 * s, cx + 5 * s, cy - 5 * s, cy + 55 * s, (110, 70, 40))
            arcade.draw_lrbt_rectangle_filled(cx - 8 * s, cx + 8 * s, cy + 55 * s, cy + 70 * s, (60, 40, 30))
            for i in range(6):
                arcade.draw_line(cx - 4 * s + i * 1.5 * s, cy - 5 * s, cx - 4 * s + i * 1.5 * s, cy + 55 * s,
                                 (200, 190, 170), 1)

    def draw_palette(self):
        arcade.draw_lrbt_rectangle_filled(0, PALETTE_W, 0, SCREEN_HEIGHT, (50, 40, 60))
        arcade.draw_lrbt_rectangle_outline(PALETTE_W - 4, PALETTE_W, 0, SCREEN_HEIGHT, (255, 200, 140), 2)
        arcade.draw_text("Предметы", 12, SCREEN_HEIGHT - 30,
                         (255, 220, 160), 18, font_name="Arial", bold=True)

        for slot in self._palette_slots():
            if slot.y < -50 or slot.y > SCREEN_HEIGHT - 40:
                continue
            hover = self.hover_palette is slot
            sel = self.selected_palette is slot
            bg = (90, 70, 110) if not (hover or sel) else (130, 100, 160)
            if sel:
                bg = (160, 120, 90)
            arcade.draw_lrbt_rectangle_filled(slot.x, slot.x + slot.size,
                                              slot.y, slot.y + slot.size, bg)
            arcade.draw_lrbt_rectangle_outline(slot.x, slot.x + slot.size,
                                               slot.y, slot.y + slot.size,
                                               (255, 220, 160), 2 if not sel else 3)
            cx = slot.x + slot.size / 2
            cy = slot.y + slot.size / 2
            self.draw_item(slot.kind, cx, cy, scale=0.16)
            arcade.draw_text(ITEM_NAMES.get(slot.kind, slot.kind),
                             slot.x + 2, slot.y - 14,
                             (255, 240, 220), 9, font_name="Arial")

        arcade.draw_text("Прокрутка — колесо мыши", 10, 10,
                         (255, 255, 255, 120), 10, font_name="Arial")

    def draw_ui(self):
        self.room_buttons = []
        bw = 120
        total_w = ROOMS_COUNT * bw + (ROOMS_COUNT - 1) * 8
        start_x = (ROOM_X1 + SCREEN_WIDTH) / 2 - total_w / 2
        for i, r in enumerate(self.rooms):
            bx = start_x + i * (bw + 8)
            by = SCREEN_HEIGHT - 70
            selected = i == self.current_room
            col = (200, 160, 80) if selected else (90, 70, 110)
            arcade.draw_lrbt_rectangle_filled(bx, bx + bw, by, by + 34, col)
            arcade.draw_lrbt_rectangle_outline(bx, bx + bw, by, by + 34,
                                               (255, 255, 255), 3 if selected else 1)
            arcade.draw_text(r.title, bx + bw / 2, by + 17,
                             (255, 255, 255), 12,
                             anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=selected)
            self.room_buttons.append((bx, bx + bw, by, by + 34, i))

        arcade.draw_text("Обои:", ROOM_X1 + 24, 60, (255, 255, 255), 14,
                         font_name="Arial", bold=True)
        self.wallpaper_buttons = []
        for i, (name, c1, c2) in enumerate(WALLPAPERS):
            bx = ROOM_X1 + 80 + i * 90
            by = 30
            bw, bh = 80, 44
            arcade.draw_lrbt_rectangle_filled(bx, bx + bw, by, by + bh, c1)
            for k in range(0, bw, 16):
                arcade.draw_lrbt_rectangle_filled(bx + k, bx + k + 8, by, by + bh, c2)
            outline = 3 if i == self.room.wallpaper_idx else 1
            arcade.draw_lrbt_rectangle_outline(bx, bx + bw, by, by + bh, (255, 255, 255), outline)
            self.wallpaper_buttons.append((bx, bx + bw, by, by + bh, i))

        arcade.draw_text("Пол:", ROOM_X1 + 560, 60, (255, 255, 255), 14,
                         font_name="Arial", bold=True)
        self.floor_buttons = []
        for i, (name, c1, c2) in enumerate(FLOORS):
            bx = ROOM_X1 + 610 + i * 90
            by = 30
            bw, bh = 80, 44
            arcade.draw_lrbt_rectangle_filled(bx, bx + bw, by, by + bh, c1)
            arcade.draw_line(bx, by + bh / 2, bx + bw, by + bh / 2, c2, 2)
            outline = 3 if i == self.room.floor_idx else 1
            arcade.draw_lrbt_rectangle_outline(bx, bx + bw, by, by + bh, (255, 255, 255), outline)
            self.floor_buttons.append((bx, bx + bw, by, by + bh, i))

        kinds = set(it.kind for it in self.room.placed)
        coziness = len(self.room.placed) + len(kinds) * 2
        arcade.draw_text(f"Уют: {coziness}", ROOM_X1 + 24, SCREEN_HEIGHT - 70,
                         (255, 240, 200), 18, font_name="Arial", bold=True)

        arcade.draw_text(
            "ЛКМ — поставить/перетащить, ПКМ — удалить, ←/→ — сменить комнату",
            ROOM_X1 + 24, 96, (255, 255, 255, 180), 12, font_name="Arial"
        )
        arcade.draw_text(
            f"Комната {self.current_room + 1}/{ROOMS_COUNT}: {self.room.title}",
            SCREEN_WIDTH - 20, SCREEN_HEIGHT - 20, (255, 255, 255, 220), 14,
            anchor_x="right", font_name="Arial"
        )

        if self.message_t > 0:
            a = int(255 * min(1.0, self.message_t))
            arcade.draw_text(self.message, SCREEN_WIDTH // 2, SCREEN_HEIGHT - 110,
                             (255, 240, 200, a), 22,
                             anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)

        arcade.draw_text(
            "Клик по двери — выход из дома",
            ROOM_X1 + 24, 120, (255, 255, 255, 180), 12, font_name="Arial"
        )

    def on_draw(self):
        self.clear()
        self.draw_background()

        for it in sorted(self.room.placed, key=lambda i: 0 if i.kind == RUG else 1):
            self.draw_item(it.kind, it.x, it.y)

        if self.dragging_item:
            self.draw_item(self.dragging_item.kind,
                           self.dragging_item.x, self.dragging_item.y, scale=1.0)
            arcade.draw_lrbt_rectangle_outline(
                self.dragging_item.x - self.dragging_item.w / 2,
                self.dragging_item.x + self.dragging_item.w / 2,
                self.dragging_item.y - self.dragging_item.h / 2,
                self.dragging_item.y + self.dragging_item.h / 2,
                (255, 255, 255, 120), 2
            )

        self.draw_palette()
        self.draw_ui()

    def on_update(self, dt):
        self.t += dt
        if self.message_t > 0:
            self.message_t -= dt
        for it in self.room.placed:
            it.update(dt)
        self.autosave_t += dt
        if self.autosave_t >= AUTOSAVE_INTERVAL:
            self.autosave_t = 0.0
            self.save_all()

    def on_mouse_motion(self, x, y, dx, dy):
        self.hover_palette = None
        for slot in self._palette_slots():
            if slot.y < -50 or slot.y > SCREEN_HEIGHT - 40:
                continue
            if slot.contains(x, y):
                self.hover_palette = slot
                break
        if self.dragging_item:
            self.dragging_item.x = x + self.drag_offset[0]
            self.dragging_item.y = y + self.drag_offset[1]

        dx1, dx2, dy1, dy2 = self.door_rect
        self.hover_door = dx1 <= x <= dx2 and dy1 <= y <= dy2
        if self.hover_door:
            arcade.draw_lrbt_rectangle_outline(1180, 1260, 80, 460, (255, 240, 180), 5)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            for (bx1, bx2, by1, by2, idx) in self.room_buttons:
                if bx1 <= x <= bx2 and by1 <= y <= by2:
                    self.switch_room(idx)
                    return
            for (bx1, bx2, by1, by2, idx) in self.wallpaper_buttons:
                if bx1 <= x <= bx2 and by1 <= y <= by2:
                    self.room.wallpaper_idx = idx
                    return
            for (bx1, bx2, by1, by2, idx) in self.floor_buttons:
                if bx1 <= x <= bx2 and by1 <= y <= by2:
                    self.room.floor_idx = idx
                    return

            if button == arcade.MOUSE_BUTTON_LEFT:
                dx1, dx2, dy1, dy2 = self.door_rect
                if dx1 <= x <= dx2 and dy1 <= y <= dy2:
                    self.save_all()
                    self.window.show_view(NewYearView())
                    return

            if x < PALETTE_W:
                for slot in self._palette_slots():
                    if slot.y < -50 or slot.y > SCREEN_HEIGHT - 40:
                        continue
                    if slot.contains(x, y):
                        self.selected_palette = slot
                        self.message = f"Выбрано: {ITEM_NAMES.get(slot.kind, slot.kind)}"
                        self.message_t = 1.2
                        return

            for it in reversed(self.room.placed):
                if it.contains(x, y):
                    self.room.placed.remove(it)
                    self.dragging_item = it
                    self.drag_offset = (it.x - x, it.y - y)
                    return

            if self.selected_palette and x > PALETTE_W:
                kind = self.selected_palette.kind
                self.room.placed.append(PlacedItem(kind, x, y))
                self.message = f"{ITEM_NAMES.get(kind, kind)} добавлен"
                self.message_t = 1.0
                self.selected_palette = None
                return

        elif button == arcade.MOUSE_BUTTON_RIGHT:
            for it in reversed(self.room.placed):
                if it.contains(x, y):
                    self.room.placed.remove(it)
                    self.message = "Удалено"
                    self.message_t = 1.0
                    return

    def on_mouse_release(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT and self.dragging_item:
            if x > PALETTE_W:
                self.room.placed.append(self.dragging_item)
            self.dragging_item = None
            self.drag_offset = (0, 0)

    def on_mouse_scroll(self, x, y, scroll_x, scroll_y):
        if x < PALETTE_W:
            self.palette_scroll += int(scroll_y) * 40
            max_scroll = max(0, (len(ORDER) // PALETTE_COLS + 1) * PALETTE_ROW_H - SCREEN_HEIGHT + 80)
            self.palette_scroll = max(0, min(max_scroll, self.palette_scroll))
        else:
            if self.selected_palette is None:
                self.selected_palette = self._palette_slots()[0]
            else:
                idx = ORDER.index(self.selected_palette.kind)
                idx = (idx - int(scroll_y)) % len(ORDER)
                self.selected_palette = PaletteSlot(ORDER[idx], 0, 0)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.save_all()
            self.window.show_view(NewYearView())
        elif key == arcade.key.LEFT or key == arcade.key.A:
            self.switch_room((self.current_room - 1) % ROOMS_COUNT)
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.switch_room((self.current_room + 1) % ROOMS_COUNT)
        elif key == arcade.key.DELETE or key == arcade.key.BACKSPACE:
            self.room.placed = []
            self.message = "Комната очищена"
            self.message_t = 1.5

    def on_close(self):
        self.save_all()


import math
import random
import json
import os
import hashlib

import arcade

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

TILE = 40
MAP_W = 200
MAP_H = 80
GRAVITY = 1600.0
JUMP_SPEED = 650.0
MOVE_SPEED = 260.0
SPRINT_MULT = 1.55
CAMERA_LERP = 0.12

AUTH_PATH = "accounts.json"
SAVE_PREFIX = "minecraft_save_"

AIR, DIRT, GRASS, STONE, WOOD, LEAVES = 0, 1, 2, 3, 4, 5
IRON, BRICK, LAVA, WATER, SAND, SNOW, COAL, GOLD = 6, 7, 8, 9, 10, 11, 12, 13
DIAMOND, PLANKS, GLASS, TORCH, TNT = 14, 15, 16, 17, 18
LADDER, CHEST, FURNACE = 19, 20, 21

STICK = 30
PICK_WOOD, PICK_STONE, PICK_IRON, PICK_DIAMOND = 31, 32, 33, 34
SWORD, APPLE, PORKCHOP, APPLE_GOLDEN, COOKED = 35, 36, 37, 38, 39

BLOCK_COLORS = {
    DIRT: (134, 96, 67), GRASS: (86, 160, 70), STONE: (130, 130, 135),
    WOOD: (120, 80, 40), LEAVES: (60, 140, 60), IRON: (150, 150, 170),
    BRICK: (180, 80, 60), LAVA: (255, 90, 0), WATER: (60, 140, 220),
    SAND: (218, 196, 140), SNOW: (235, 240, 245), COAL: (48, 48, 52),
    GOLD: (240, 200, 60), DIAMOND: (110, 220, 220), PLANKS: (170, 125, 70),
    GLASS: (190, 220, 240), TORCH: (120, 85, 45), TNT: (200, 60, 50),
    LADDER: (150, 110, 60), CHEST: (150, 100, 50), FURNACE: (110, 110, 115),
}

SOLID_BLOCKS = {DIRT, GRASS, STONE, WOOD, LEAVES, IRON, BRICK, SAND, SNOW,
                COAL, GOLD, DIAMOND, PLANKS, GLASS, TNT, CHEST, FURNACE}
CLIMBABLE = {LADDER}
ALL_BLOCKS = [DIRT, GRASS, STONE, WOOD, PLANKS, LEAVES, TORCH, GLASS, BRICK,
              TNT, SAND, SNOW, IRON, COAL, GOLD, DIAMOND, LAVA, WATER,
              LADDER, CHEST, FURNACE]
ALL_ITEMS = ALL_BLOCKS + [STICK, PICK_WOOD, PICK_STONE, PICK_IRON,
                          PICK_DIAMOND, SWORD, APPLE, PORKCHOP,
                          APPLE_GOLDEN, COOKED]

ITEM_NAMES = {
    DIRT: "Земля", GRASS: "Трава", STONE: "Камень", WOOD: "Дерево",
    LEAVES: "Листва", IRON: "Железо", BRICK: "Кирпичи", LAVA: "Лава",
    WATER: "Вода", SAND: "Песок", SNOW: "Снег", COAL: "Уголь",
    GOLD: "Золото", DIAMOND: "Алмаз", PLANKS: "Доски", GLASS: "Стекло",
    TORCH: "Факел", TNT: "ТНТ", LADDER: "Лестница", CHEST: "Сундук",
    FURNACE: "Печь", STICK: "Палка",
    PICK_WOOD: "Деревянная кирка", PICK_STONE: "Каменная кирка",
    PICK_IRON: "Железная кирка", PICK_DIAMOND: "Алмазная кирка",
    SWORD: "Железный меч", APPLE: "Яблоко", PORKCHOP: "Свинина",
    APPLE_GOLDEN: "Золотое яблоко", COOKED: "Жареная свинина",
}

BREAK_TIME = {
    DIRT: 0.3, GRASS: 0.35, SAND: 0.3, SNOW: 0.25, LEAVES: 0.12,
    WOOD: 0.4, PLANKS: 0.4, TORCH: 0.05, GLASS: 0.25, LADDER: 0.3,
    CHEST: 0.5, FURNACE: 1.0,
    STONE: 0.7, BRICK: 0.7, IRON: 0.9, COAL: 0.8, GOLD: 0.9,
    DIAMOND: 1.2, TNT: 0.4, LAVA: 999, WATER: 999,
}

PICK_MULT = {None: 1.0, PICK_WOOD: 2.0, PICK_STONE: 3.0,
             PICK_IRON: 5.0, PICK_DIAMOND: 9.0}

TOOL_DUR = {PICK_WOOD: 60, PICK_STONE: 132, PICK_IRON: 250,
            PICK_DIAMOND: 900, SWORD: 250}

FOOD = {APPLE: (15, 4), PORKCHOP: (40, 6), COOKED: (60, 10),
        APPLE_GOLDEN: (100, 20)}

RECIPES = [
    {"name": "Доски ×4", "result": PLANKS, "count": 4, "ing": {WOOD: 1}},
    {"name": "Палки ×4", "result": STICK, "count": 4, "ing": {PLANKS: 2}},
    {"name": "Деревянная кирка", "result": PICK_WOOD, "count": 1,
     "ing": {PLANKS: 3, STICK: 2}},
    {"name": "Каменная кирка", "result": PICK_STONE, "count": 1,
     "ing": {STONE: 3, STICK: 2}},
    {"name": "Железная кирка", "result": PICK_IRON, "count": 1,
     "ing": {IRON: 3, STICK: 2}},
    {"name": "Алмазная кирка", "result": PICK_DIAMOND, "count": 1,
     "ing": {DIAMOND: 3, STICK: 2}},
    {"name": "Железный меч", "result": SWORD, "count": 1,
     "ing": {IRON: 2, STICK: 1}},
    {"name": "Факелы ×4", "result": TORCH, "count": 4,
     "ing": {COAL: 1, STICK: 1}},
    {"name": "Стекло ×4", "result": GLASS, "count": 4,
     "ing": {SAND: 4, COAL: 1}, "furnace": True},
    {"name": "Кирпичи ×2", "result": BRICK, "count": 2,
     "ing": {STONE: 4, COAL: 1}, "furnace": True},
    {"name": "ТНТ", "result": TNT, "count": 1, "ing": {SAND: 4, COAL: 2}},
    {"name": "Золотое яблоко", "result": APPLE_GOLDEN, "count": 1,
     "ing": {GOLD: 2, APPLE: 1}},
    {"name": "Сундук", "result": CHEST, "count": 1, "ing": {PLANKS: 8}},
    {"name": "Печь", "result": FURNACE, "count": 1, "ing": {STONE: 8}},
    {"name": "Лестницы ×3", "result": LADDER, "count": 3, "ing": {STICK: 7}},
    {"name": "Жареная свинина", "result": COOKED, "count": 1,
     "ing": {PORKCHOP: 1, COAL: 1}, "furnace": True},
]

ACHIEVEMENTS = [
    ("first_wood", "Первое дерево", "Сломай блок дерева"),
    ("planks", "Столяр", "Скрафти доски"),
    ("pick_wood", "Горняк", "Скрафти деревянную кирку"),
    ("stone", "Каменный век", "Добудь камень"),
    ("iron", "Железный век", "Добудь железо"),
    ("gold", "Золотая лихорадка", "Добудь золото"),
    ("diamond", "Алмазы!", "Добудь алмаз"),
    ("diamond_pick", "Алмазный горняк", "Скрафти алмазную кирку"),
    ("sword", "Вооружён", "Скрафти железный меч"),
    ("kill_zombie", "Охотник на зомби", "Победи зомби"),
    ("kill_skeleton", "Меткий", "Победи скелета"),
    ("kill_creeper", "Шипение навсегда", "Победи крипера"),
    ("cook", "Шеф-повар", "Пожарь свинину в печи"),
    ("survive_night", "Первая ночь", "Переживи ночь"),
    ("rich", "Накопитель", "Собери 100 предметов"),
]

ACH_NAMES = {a[0]: a[1] for a in ACHIEVEMENTS}

HOTBAR_SLOTS = 9
TOTAL_SLOTS = 36
CHEST_SLOTS = 27

TOOLS = {PICK_WOOD, PICK_STONE, PICK_IRON, PICK_DIAMOND, SWORD}


def stack_limit(kind):
    return 1 if kind in TOOLS else 64


def color_rgb(c):
    return c[:3] if isinstance(c, tuple) else c[:3]


def _hash01(n, seed):
    n = (n * 374761393 + seed * 668265263) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0x7FFFFFFF) / 0x7FFFFFFF


def noise1(x, seed, octaves=4):
    total, amp, freq, norm = 0.0, 1.0, 1.0, 0.0
    for o in range(octaves):
        i = math.floor(x * freq)
        f = x * freq - i
        s = f * f * (3 - 2 * f)
        a = _hash01(i, seed + o * 101)
        b = _hash01(i + 1, seed + o * 101)
        total += (a + (b - a) * s) * amp
        norm += amp
        amp *= 0.5
        freq *= 2.0
    return total / norm


def noise2(x, y, seed):
    xi, yi = math.floor(x), math.floor(y)
    xf, yf = x - xi, y - yi
    sx = xf * xf * (3 - 2 * xf)
    sy = yf * yf * (3 - 2 * yf)

    def h(i, j):
        n = (i * 374761393 + j * 668265263 + seed * 1442695041) & 0xFFFFFFFF
        n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
        return ((n ^ (n >> 16)) & 0x7FFFFFFF) / 0x7FFFFFFF

    a, b = h(xi, yi), h(xi + 1, yi)
    c, d = h(xi, yi + 1), h(xi + 1, yi + 1)
    top = a + (b - a) * sx
    bot = c + (d - c) * sx
    return top + (bot - top) * sy


class World:
    SEA_LEVEL = MAP_H // 2 - 4

    def __init__(self):
        self.width = MAP_W
        self.height = MAP_H
        self.grid = [[AIR for _ in range(MAP_W)] for _ in range(MAP_H)]
        self.sky = [[0] * MAP_W for _ in range(MAP_H)]
        self.torch_light = [[0] * MAP_W for _ in range(MAP_H)]
        self.chest_loot = {}
        self.generate()
        self.recompute_light()

    def generate(self):
        self.grid = [[AIR for _ in range(MAP_W)] for _ in range(MAP_H)]
        self.chest_loot = {}
        seed = random.randint(1, 10 ** 9)
        heights, biomes = [], []

        for x in range(MAP_W):
            biome = noise1(x * 0.02, seed + 900, 3)
            biomes.append(biome)
            n = noise1(x * 0.05, seed)
            rough = noise1(x * 0.18, seed + 50)
            h = MAP_H // 2 - 2 + int((n - 0.5) * 16 + (rough - 0.5) * 5)
            if biome > 0.55:
                m = noise1(x * 0.09, seed + 77)
                h += int((biome - 0.55) * 120 * (0.4 + 0.6 * m))
            heights.append(max(10, min(MAP_H - 8, h)))

        for x in range(MAP_W):
            top = heights[x]
            biome = biomes[x]
            for y in range(top):
                d = (top - 1) - y
                if y <= 1:
                    kind = LAVA
                elif d == 0:
                    if biome < 0.28:
                        kind = SAND
                    elif top > MAP_H - 20:
                        kind = SNOW
                    else:
                        kind = GRASS
                elif d <= 3:
                    kind = SAND if biome < 0.28 else DIRT
                else:
                    kind = STONE
                self.grid[y][x] = kind

        for x in range(MAP_W):
            top = heights[x]
            for y in range(2, top - 2):
                if self.grid[y][x] not in (STONE, DIRT, IRON, COAL, GOLD):
                    continue
                depth = top - y
                c = (noise2(x * 0.07, y * 0.07, seed + 1) * 0.7
                     + noise2(x * 0.16, y * 0.16, seed + 2) * 0.3)
                if c > 0.74 - min(0.06, depth / 600):
                    self.grid[y][x] = AIR
                    if y <= 8 and noise2(x * 0.2, y * 0.2, seed + 3) > 0.5:
                        self.grid[y][x] = LAVA

        for x in range(MAP_W):
            for y in range(2, heights[x] - 2):
                if self.grid[y][x] != STONE:
                    continue
                if noise2(x * 0.3, y * 0.3, seed + 11) > 0.80 and 5 < y < heights[x] - 6:
                    self.grid[y][x] = COAL
                elif noise2(x * 0.32, y * 0.32, seed + 12) > 0.82 and y < 30:
                    self.grid[y][x] = IRON
                elif noise2(x * 0.5, y * 0.5, seed + 13) > 0.86 and y < 16:
                    self.grid[y][x] = GOLD
                elif noise2(x * 0.55, y * 0.55, seed + 14) > 0.90 and y < 10:
                    self.grid[y][x] = DIAMOND

        for x in range(MAP_W):
            for y in range(heights[x], self.SEA_LEVEL + 1):
                if self.grid[y][x] == AIR:
                    self.grid[y][x] = WATER

        for x in range(MAP_W):
            for y in range(MAP_H):
                if self.grid[y][x] == WATER:
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < MAP_W and 0 <= ny < MAP_H:
                                if self.grid[ny][nx] in (GRASS, DIRT):
                                    self.grid[ny][nx] = SAND

        last_tree = -10
        for x in range(4, MAP_W - 4):
            top = heights[x]
            biome = biomes[x]
            if self.grid[top - 1][x] != GRASS:
                continue
            if x - last_tree < (7 if biome > 0.5 else 5):
                continue
            if random.random() < (0.75 if biome < 0.55 else 0.25):
                trunk = random.randint(4, 7)
                for hgt in range(trunk):
                    self.grid[top + hgt][x] = WOOD
                for ly in range(top + trunk - 1, top + trunk + 3):
                    rad = 2 if ly < top + trunk + 1 else 1
                    for lx in range(x - rad, x + rad + 1):
                        if 0 <= lx < MAP_W and 0 <= ly < MAP_H:
                            if self.grid[ly][lx] == AIR:
                                self.grid[ly][lx] = LEAVES
                last_tree = x

        # сундуки-сокровищницы в пещерах
        loot_table = [
            (TORCH, 4), (COAL, 5), (IRON, 3), (APPLE, 2), (GOLD, 2),
            (DIAMOND, 1), (APPLE_GOLDEN, 1), (TNT, 1), (STICK, 6),
        ]
        placed = 0
        for _ in range(400):
            if placed >= 14:
                break
            x = random.randint(4, MAP_W - 5)
            y = random.randint(4, heights[x] - 6)
            if self.grid[y][x] != AIR:
                continue
            if self.grid[y - 1][x] not in (STONE, DIRT):
                continue
            wall = False
            for dx, dy in ((1, 0), (-1, 0), (0, 1)):
                if self.grid[y + dy][x + dx] in (STONE, DIRT):
                    wall = True
            if not wall:
                continue
            self.grid[y][x] = CHEST
            loot = []
            for kind, mx in loot_table:
                if random.random() < 0.25:
                    loot.append([kind, random.randint(1, mx)])
            if not loot:
                loot.append([TORCH, 2])
            self.chest_loot[(x, y)] = loot
            placed += 1

    def light_cost(self, kind):
        if kind in (AIR, TORCH, GLASS, LADDER):
            return 1
        if kind == WATER:
            return 2
        if kind == LEAVES:
            return 3
        return 99

    def recompute_light(self):
        sky = self.sky
        tl = self.torch_light
        for y in range(MAP_H):
            sky[y] = [0] * MAP_W
            tl[y] = [0] * MAP_W

        for x in range(MAP_W):
            light = 15
            for y in range(MAP_H - 1, -1, -1):
                kind = self.grid[y][x]
                if kind in (AIR, TORCH, GLASS, LADDER):
                    sky[y][x] = light
                elif kind == WATER:
                    light = max(0, light - 2)
                    sky[y][x] = light
                elif kind == LEAVES:
                    sky[y][x] = light
                else:
                    sky[y][x] = 0
                    light = 0

        from collections import deque

        def bfs(light_grid, sources):
            q = deque()
            for (sx, sy, lv) in sources:
                if lv > light_grid[sy][sx]:
                    light_grid[sy][sx] = lv
                    q.append((sx, sy))
            while q:
                x, y = q.popleft()
                lv = light_grid[y][x]
                if lv <= 1:
                    continue
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if not (0 <= nx < MAP_W and 0 <= ny < MAP_H):
                        continue
                    nl = lv - self.light_cost(self.grid[ny][nx])
                    if nl > light_grid[ny][nx]:
                        light_grid[ny][nx] = nl
                        q.append((nx, ny))

        sky_sources = []
        torch_sources = []
        for y in range(MAP_H):
            for x in range(MAP_W):
                if sky[y][x] > 1:
                    sky_sources.append((x, y, sky[y][x]))
                if self.grid[y][x] == TORCH:
                    torch_sources.append((x, y, 14))
        bfs(sky, sky_sources)
        bfs(tl, torch_sources)

    def light_at(self, x, y, day):
        if not (0 <= x < MAP_W and 0 <= y < MAP_H):
            return 0
        s = self.sky[y][x] * day
        t = self.torch_light[y][x]
        return max(s, t)

    def get(self, x, y):
        if 0 <= x < MAP_W and 0 <= y < MAP_H:
            return self.grid[y][x]
        return STONE

    def set(self, x, y, kind):
        if 0 <= x < MAP_W and 0 <= y < MAP_H:
            self.grid[y][x] = kind

    def is_solid(self, x, y):
        return self.get(x, y) in SOLID_BLOCKS


def entity_resolve_x(world, ent):
    x1 = int(ent.left // TILE)
    x2 = int(ent.right // TILE)
    y1 = int(ent.bottom // TILE)
    y2 = int(ent.top // TILE)
    for ty in range(y1, y2 + 1):
        for tx in range(x1, x2 + 1):
            if world.is_solid(tx, ty):
                if ent.vx > 0:
                    ent.x = tx * TILE - ent.w / 2 - 0.1
                elif ent.vx < 0:
                    ent.x = (tx + 1) * TILE + ent.w / 2 + 0.1
                ent.vx = 0
                ent.hit_wall = True
                return


def entity_resolve_y(world, ent):
    x1 = int(ent.left // TILE)
    x2 = int(ent.right // TILE)
    y1 = int(ent.bottom // TILE)
    y2 = int(ent.top // TILE)
    for ty in range(y1, y2 + 1):
        for tx in range(x1, x2 + 1):
            if world.is_solid(tx, ty):
                if ent.vy > 0:
                    ent.y = ty * TILE - ent.h / 2 - 0.1
                    ent.vy = 0
                elif ent.vy < 0:
                    ent.y = (ty + 1) * TILE + ent.h / 2 + 0.1
                    ent.vy = 0
                    ent.on_ground = True
                return


def collide_move(world, ent, dt):
    ent.on_ground = False
    ent.hit_wall = False
    impact = 0.0
    speed = max(abs(ent.vx), abs(ent.vy))
    steps = max(1, math.ceil(speed * dt / (TILE * 0.5)))
    sub = dt / steps
    for _ in range(steps):
        pre_vy = ent.vy
        ent.x += ent.vx * sub
        entity_resolve_x(world, ent)
        ent.y += ent.vy * sub
        entity_resolve_y(world, ent)
        if ent.on_ground and pre_vy < 0:
            impact = max(impact, -pre_vy)
            ent.vy = 0
    return impact


class Player:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.w, self.h = 28, 48
        self.vx = self.vy = 0.0
        self.on_ground = False
        self.hit_wall = False
        self.facing = 1
        self.walk_timer = 0.0
        self.anim_frame = 0
        self.hp = 100
        self.air = 10.0
        self.hunger = 20.0
        self.knock = [0.0, 0.0]
        self.attack_cd = 0.0
        self.hurt_cd = 0.0
        self.in_water = False
        self.head_water = False
        self.on_ladder = False
        self.sprinting = False

    @property
    def left(self):
        return self.x - self.w / 2

    @property
    def right(self):
        return self.x + self.w / 2

    @property
    def bottom(self):
        return self.y - self.h / 2

    @property
    def top(self):
        return self.y + self.h / 2


class Mob:
    def __init__(self, x, y, kind):
        self.kind = kind
        self.x, self.y = x, y
        if kind == "zombie":
            self.w, self.h = 26, 46
            self.hp, self.speed = 20, 90
        elif kind == "skeleton":
            self.w, self.h = 26, 46
            self.hp, self.speed = 16, 75
        elif kind == "creeper":
            self.w, self.h = 26, 40
            self.hp, self.speed = 16, 110
        else:
            self.w, self.h = 38, 28
            self.hp, self.speed = 20, 55
        self.vx = self.vy = 0.0
        self.on_ground = False
        self.hit_wall = False
        self.facing = random.choice([-1, 1])
        self.wander = 0.0
        self.burning = 0.0
        self.hit_cd = 0.0
        self.fuse = 0.0
        self.shoot_cd = random.uniform(1.0, 2.5)

    @property
    def left(self):
        return self.x - self.w / 2

    @property
    def right(self):
        return self.x + self.w / 2

    @property
    def bottom(self):
        return self.y - self.h / 2

    @property
    def top(self):
        return self.y + self.h / 2


class MiniMinecraft(arcade.View):
    def __init__(self):
        super().__init__()
        arcade.set_background_color((18, 28, 58))
        self.world = World()
        self.player = Player(MAP_W * TILE / 2, MAP_H * TILE / 2)
        self.camera = arcade.camera.Camera2D()
        self.screen_camera = arcade.camera.Camera2D()
        self.screen_camera.position = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        self.keys = set()
        self.mouse_buttons = set()
        self.selected = 0
        self.elapsed_time = 0.0
        self.day_timer = 0.0
        self.days = 0
        self.particles = []
        self.mouse_x = self.mouse_y = 0
        self.break_timer = 0.0
        self.break_target = None
        self.inventory_open = False
        self.craft_open = False
        self.mobs = []
        self.arrows = []
        self.falling = []
        self.autosave_t = 0.0
        self.sand_scan = 0.0
        self.save_path = SAVE_PREFIX + "default.json"
        self.player_name = ""
        self.fuse = []
        self.shake = 0.0
        self.spawn_timer = 0.0
        self.damage_flash = 0.0
        self.spawn_point = (0, 0)
        self.craft_buttons = []
        self.slots = [None] * TOTAL_SLOTS
        self.drag = None
        self.inv_slot_rects = []
        self.chest_slot_rects = []
        self.chests = {}
        self.achievements = set()
        self.auth = "menu"
        self.auth_step = 0
        self.auth_login = ""
        self.auth_pwd = ""
        self.auth_pwd2 = ""
        self.auth_msg = ""
        self.auth_buttons = []
        self.ach_notifs = []
        for key, loot in self.world.chest_loot.items():
            cells = [None] * CHEST_SLOTS
            for i, (kind, n) in enumerate(loot):
                cells[i] = [kind, n, TOOL_DUR.get(kind)]
            self.chests[key] = cells
        self.open_chest = None
        self.unlocked = set()
        self.notifications = []
        self.weather = {"mode": "clear", "t": random.uniform(80, 140), "level": 0.0}
        self.lightning = 0.0
        self.bolt = None
        self.stars = [(random.uniform(0, SCREEN_WIDTH),
                       random.uniform(SCREEN_HEIGHT * 0.35, SCREEN_HEIGHT),
                       random.uniform(0.8, 2.0),
                       random.uniform(0, math.tau)) for _ in range(90)]
        self.clouds = []
        self.snowflakes = []
        for _ in range(220):
            self.snowflakes.append({
                "x": random.uniform(0, SCREEN_WIDTH),
                "y": random.uniform(0, SCREEN_HEIGHT),
                "r": random.uniform(1.0, 3.0),
                "vy": random.uniform(30, 90),
                "vx": random.uniform(-15, 15),
                "ph": random.uniform(0, math.tau),
            })
        self.garland_phase = 0.0
        self.xmas_t = 0.0
        for _ in range(12):
            self.clouds.append({
                "x": random.uniform(-300, MAP_W * TILE + 300),
                "y": random.uniform(MAP_H * TILE * 0.72, MAP_H * TILE * 0.95),
                "w": random.uniform(120, 320),
                "v": random.uniform(5, 14),
            })

    def auth_reset(self, mode):
        self.auth = mode
        self.auth_step = 0
        self.auth_login = self.auth_pwd = self.auth_pwd2 = ""
        self.auth_msg = ""

    def auth_draw_field(self, x1, y1, x2, y2, label, value, active):
        col = (255, 215, 120) if active else (255, 255, 255, 120)
        arcade.draw_lrbt_rectangle_filled(x1, x2, y1, y2, (255, 255, 255, 30))
        arcade.draw_lrbt_rectangle_outline(x1, x2, y1, y2, col, 2 if active else 1)
        arcade.draw_text(label, x1 + 6, y2 + 6, (255, 255, 255, 210), 12,
                         anchor_x="left", anchor_y="bottom")
        cursor = "|" if active and int(self.elapsed_time * 2) % 2 == 0 else ""
        arcade.draw_text(value + cursor, x1 + 10, (y1 + y2) / 2,
                         arcade.color.WHITE, 15, anchor_x="left",
                         anchor_y="center")

    def auth_draw(self):
        self.auth_buttons = []
        arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT,
                                          (16, 22, 36))
        arcade.draw_text("Minecraft 2D Deluxe", SCREEN_WIDTH / 2,
                         SCREEN_HEIGHT - 80, (255, 235, 180), 34,
                         anchor_x="center", bold=True)

        pw, ph = 520, 400
        px, py = (SCREEN_WIDTH - pw) / 2, (SCREEN_HEIGHT - ph) / 2
        arcade.draw_lrbt_rectangle_filled(px, px + pw, py, py + ph,
                                          (40, 34, 56, 240))
        arcade.draw_lrbt_rectangle_outline(px, px + pw, py, py + ph,
                                           (255, 215, 120), 3)

        if self.auth == "menu":
            arcade.draw_text("Вход в игру", SCREEN_WIDTH / 2, py + ph - 46,
                             arcade.color.WHITE, 20, anchor_x="center", bold=True)
            items = [("Войти по логину и паролю", "login"),
                     ("Регистрация нового игрока", "register"),
                     ("Выход из игры", "quit")]
            by = py + ph - 110
            for label, act in items:
                arcade.draw_lrbt_rectangle_filled(px + 60, px + pw - 60,
                                                  by - 44, by, (255, 255, 255, 30))
                arcade.draw_lrbt_rectangle_outline(px + 60, px + pw - 60,
                                                   by - 44, by,
                                                   (255, 215, 120), 2)
                arcade.draw_text(label, SCREEN_WIDTH / 2, by - 22,
                                 arcade.color.WHITE, 15, anchor_x="center",
                                 anchor_y="center", bold=True)
                self.auth_buttons.append((px + 60, px + pw - 60, by - 44, by, act))
                by -= 70
        else:
            titles = {"login": "Вход", "register": "Регистрация"}
            arcade.draw_text(titles[self.auth], SCREEN_WIDTH / 2, py + ph - 46,
                             arcade.color.WHITE, 20, anchor_x="center", bold=True)
            labels = (["Логин", "Пароль"] if self.auth == "login"
                      else ["Логин", "Пароль", "Повторите пароль"])
            vals = [self.auth_login, self.auth_pwd, self.auth_pwd2]
            fx1, fx2 = px + 60, px + pw - 60
            fy = py + ph - 110
            for i, lab in enumerate(labels):
                shown = vals[i] if i == 0 else "•" * len(vals[i])
                self.auth_draw_field(fx1, fy - 44, fx2, fy, lab, shown,
                                     i == self.auth_step)
                self.auth_buttons.append((fx1, fx2, fy - 44, fy, "field%d" % i))
                fy -= 72
            for label, act, col in (("Продолжить", "submit", (90, 190, 90)),
                                    ("Назад", "back", (150, 150, 160))):
                bx1, bx2 = px + 60, px + pw / 2 - 10 if act == "submit" else px + pw / 2 + 10
                if act == "submit":
                    bx2 = px + pw / 2 - 10
                else:
                    bx1 = px + pw / 2 + 10
                    bx2 = px + pw - 60
                arcade.draw_lrbt_rectangle_filled(bx1, bx2, py + 40, py + 84, col)
                arcade.draw_text(label, (bx1 + bx2) / 2, py + 62, (20, 20, 20), 14,
                                 anchor_x="center", anchor_y="center", bold=True)
                self.auth_buttons.append((bx1, bx2, py + 40, py + 84, act))
            if self.auth_msg:
                arcade.draw_text(self.auth_msg, SCREEN_WIDTH / 2, py + 14,
                                 (255, 120, 110), 13, anchor_x="center",
                                 anchor_y="center")
        arcade.draw_text("Enter — продолжить, Tab — следующее поле, "
                         "Backspace — стереть, Esc — выход",
                         SCREEN_WIDTH / 2, 40, (255, 255, 255, 160), 12,
                         anchor_x="center", anchor_y="center")

    def auth_click(self, x, y):
        for (x1, x2, y1, y2, act) in self.auth_buttons:
            if not (x1 <= x <= x2 and y1 <= y <= y2):
                continue
            if act.startswith("field"):
                self.auth_step = int(act[5:])
            elif act == "submit":
                self.auth_submit()
            elif act == "back":
                self.auth = "menu"
                self.auth_msg = ""
            elif act == "login":
                self.auth_reset("login")
            elif act == "register":
                self.auth_reset("register")
            elif act == "quit":
                self.window.show_view(NewYearView())
            return

    def auth_text(self, ch):
        if self.auth == "menu" or not ch or not ch.isprintable() or ch == " ":
            return
        if self.auth_step == 0:
            if len(self.auth_login) < 20:
                self.auth_login += ch
        elif self.auth_step == 1 and len(self.auth_pwd) < 32:
            self.auth_pwd += ch
        elif self.auth_step == 2 and len(self.auth_pwd2) < 32:
            self.auth_pwd2 += ch

    def auth_key(self, key):
        bufs = {0: "auth_login", 1: "auth_pwd", 2: "auth_pwd2"}
        if key == arcade.key.BACKSPACE:
            buf = getattr(self, bufs[self.auth_step])
            setattr(self, bufs[self.auth_step], buf[:-1])
        elif key == arcade.key.TAB:
            fields = 2 if self.auth == "login" else 3
            self.auth_step = (self.auth_step + 1) % fields
        elif key == arcade.key.ENTER or key == arcade.key.NUM_ENTER:
            self.auth_submit()
        elif key == arcade.key.ESCAPE:
            self.window.show_view(NewYearView())

    def auth_submit(self):
        if self.auth == "login":
            accounts = load_accounts()
            if self.auth_login not in accounts:
                self.auth_msg = "Такого логина нет — зарегистрируйтесь."
                return
            if accounts[self.auth_login] != hash_password(self.auth_login,
                                                          self.auth_pwd):
                self.auth_msg = "Неверный пароль."
                return
            self.finish_auth(self.auth_login)
        else:
            accounts = load_accounts()
            if (not self.auth_login
                    or any(c in self.auth_login for c in '/\\:*?"<>|. ')):
                self.auth_msg = "Некорректный логин."
                return
            if self.auth_login in accounts:
                self.auth_msg = "Логин уже занят."
                return
            if not self.auth_pwd:
                self.auth_msg = "Введите пароль."
                return
            if self.auth_pwd != self.auth_pwd2:
                self.auth_msg = "Пароли не совпадают."
                return
            accounts[self.auth_login] = hash_password(self.auth_login,
                                                      self.auth_pwd)
            save_accounts(accounts)
            self.finish_auth(self.auth_login)

    def finish_auth(self, login):
        self.auth = None
        self.save_path = SAVE_PREFIX + login + ".json"
        self.player_name = login
        self.window.set_caption(f"Minecraft 2D Deluxe — {login}")
        if os.path.exists(self.save_path):
            self.load_game()
        else:
            tx, ty = find_spawn(self.world)
            px = tx * TILE + TILE / 2
            py = (ty + 1) * TILE + self.player.h / 2 + 4
            while player_in_solid_pos(self.world, px, py):
                py += TILE
            self.player.x, self.player.y = px, py
            self.spawn_point = (px, py)
            self.camera.position = (px, py + 40)

    # ---------- координаты и сетка ----------

    def tile_at_mouse(self):
        wx = self.mouse_x + self.camera.position[0] - SCREEN_WIDTH / 2
        wy = self.mouse_y + self.camera.position[1] - SCREEN_HEIGHT / 2
        return int(wx // TILE), int(wy // TILE)

    def mouse_world(self):
        wx = self.mouse_x + self.camera.position[0] - SCREEN_WIDTH / 2
        wy = self.mouse_y + self.camera.position[1] - SCREEN_HEIGHT / 2
        return wx, wy

    def player_overlaps(self, tx, ty):
        p = self.player
        bx1, bx2 = tx * TILE, tx * TILE + TILE
        by1, by2 = ty * TILE, ty * TILE + TILE
        return not (p.right <= bx1 or p.left >= bx2
                    or p.top <= by1 or p.bottom >= by2)

    def furnace_near(self):
        p = self.player
        ptx, pty = int(p.x // TILE), int(p.y // TILE)
        for ty in range(pty - 3, pty + 4):
            for tx in range(ptx - 3, ptx + 4):
                if self.world.get(tx, ty) == FURNACE:
                    return True
        return False

    # ---------- инвентарь ----------

    def count_item(self, kind):
        return sum(s[1] for s in self.slots if s and s[0] == kind)

    def add_item(self, kind, n=1, dur=None):
        lim = stack_limit(kind)
        if kind in TOOLS:
            dur = TOOL_DUR.get(kind)
        remaining = n
        for i, s in enumerate(self.slots):
            if remaining <= 0:
                break
            if s and s[0] == kind and s[1] < lim:
                take = min(lim - s[1], remaining)
                self.slots[i][1] += take
                remaining -= take
        for i, s in enumerate(self.slots):
            if remaining <= 0:
                break
            if s is None:
                take = min(lim, remaining)
                self.slots[i] = [kind, take, dur]
                remaining -= take
        return remaining

    def consume_item(self, kind, n):
        if self.count_item(kind) < n:
            return False
        remaining = n
        for i in range(TOTAL_SLOTS - 1, -1, -1):
            if remaining <= 0:
                break
            s = self.slots[i]
            if s and s[0] == kind:
                take = min(s[1], remaining)
                remaining -= take
                self.slots[i] = [s[0], s[1] - take, s[2]] if s[1] - take > 0 else None
        return True

    def damage_tool(self, kind, amount=1):
        for i in range(TOTAL_SLOTS):
            s = self.slots[i]
            if s and s[0] == kind:
                s[2] = (s[2] or TOOL_DUR.get(kind, 100)) - amount
                if s[2] <= 0:
                    self.slots[i] = None
                    self.spawn_particles(self.player.x, self.player.y + 10,
                                         (200, 200, 200), 10, 120)
                return

    def best_pick(self):
        for k in (PICK_DIAMOND, PICK_IRON, PICK_STONE, PICK_WOOD):
            if self.count_item(k) > 0:
                return k
        return None

    def best_sword(self):
        return SWORD if self.count_item(SWORD) > 0 else None

    def best_meal(self):
        for k in (APPLE, PORKCHOP, COOKED, APPLE_GOLDEN):
            if self.count_item(k) > 0:
                return k
        return None

    def unlock(self, name):
        if not hasattr(self, "achievements"):
            self.achievements = set()
        if not hasattr(self, "ach_notifs"):
            self.ach_notifs = []
        if name not in self.achievements:
            self.achievements.add(name)
            self.ach_notifs.append([name, 0.0])

    # ---------- частицы и урон ----------

    def spawn_particles(self, wx, wy, color, n=12, spread=180):
        rgb = color_rgb(color)
        for _ in range(n):
            ang = random.uniform(0, math.tau)
            sp = random.uniform(40, spread)
            self.particles.append({
                "x": wx, "y": wy,
                "vx": math.cos(ang) * sp,
                "vy": math.sin(ang) * sp + 60,
                "life": random.uniform(0.3, 0.7),
                "max": 0.7,
                "color": rgb if random.random() > 0.25 else (255, 255, 255),
                "size": random.uniform(2, 5),
            })

    def hurt_player(self, dmg):
        if dmg <= 0 or self.player.hurt_cd > 0 or self.player.hp <= 0:
            return
        self.player.hp -= dmg
        self.player.hurt_cd = 0.4
        self.damage_flash = min(1.0, self.damage_flash + 0.6)
        if self.player.hp <= 0:
            self.respawn()

    def respawn(self):
        p = self.player
        p.hp = 100
        p.air = 10.0
        p.hunger = max(p.hunger, 10)
        p.x, p.y = self.spawn_point
        p.vx = p.vy = 0.0
        self.damage_flash = 1.0
        while self.player_in_solid_ent(p):
            p.y += TILE

    def player_in_solid_ent(self, p):
        x1, x2 = int(p.left // TILE), int(p.right // TILE)
        y1, y2 = int(p.bottom // TILE), int(p.top // TILE)
        for ty in range(y1, y2 + 1):
            for tx in range(x1, x2 + 1):
                if self.world.is_solid(tx, ty):
                    return True
        return False

    # ---------- мобы и стрелы ----------

    def try_spawn_mob(self):
        day = (math.sin(self.day_timer * 0.05) + 1) / 2
        night = day < 0.35
        px, py = int(self.player.x // TILE), int(self.player.y // TILE)
        counts = {}
        for m in self.mobs:
            counts[m.kind] = counts.get(m.kind, 0) + 1
        kinds = []
        if counts.get("zombie", 0) < 8 and (night or counts.get("zombie", 0) < 3):
            kinds.append("zombie")
        if counts.get("skeleton", 0) < 5 and (night or counts.get("skeleton", 0) < 2):
            kinds.append("skeleton")
        if counts.get("creeper", 0) < 4:
            kinds.append("creeper")
        if counts.get("pig", 0) < 5 and day > 0.5:
            kinds.append("pig")
        if not kinds:
            return
        kind = random.choice(kinds)
        for _ in range(14):
            tx = int(px + random.randint(-25, 25))
            if not (2 <= tx < MAP_W - 2):
                continue
            top = 0
            for ty in range(MAP_H - 1, -1, -1):
                if self.world.is_solid(tx, ty):
                    top = ty
                    break
            if top == 0 or top > MAP_H - 3:
                continue
            if self.world.get(tx, top) in (WOOD, LEAVES, CHEST):
                continue
            if not all(self.world.get(tx, yy) == AIR for yy in (top + 1, top + 2)):
                continue
            light = self.world.light_at(tx, top + 1, day)
            if kind in ("zombie", "skeleton") and light > 3 and not night:
                continue
            if kind == "creeper" and light > 4:
                continue
            if kind == "pig" and light < 7:
                continue
            if abs(tx - px) < 12:
                continue
            m = Mob(tx * TILE + TILE / 2, (top + 1) * TILE + 24, kind)
            m.y = (top + 1) * TILE + m.h / 2 + 2
            self.mobs.append(m)
            return

    def update_mobs(self, dt):
        day = (math.sin(self.day_timer * 0.05) + 1) / 2
        p = self.player
        for m in self.mobs:
            m.hit_cd -= dt
            tx, ty = int(m.x // TILE), int(m.y // TILE)
            light = self.world.light_at(tx, ty, day)
            dx, dy = p.x - m.x, p.y - m.y
            dist = max(0.001, math.hypot(dx, dy))

            if m.kind == "zombie":
                if light >= 10:
                    m.burning += dt
                    if random.random() < 0.3:
                        self.spawn_particles(m.x, m.y, (255, 140, 40), 2, 60)
                    if m.burning > 0.25:
                        m.hp -= 8 * dt * 4
                        m.burning = 0.0
                else:
                    m.burning = max(0.0, m.burning - dt)
                if dist < 500:
                    m.facing = 1 if dx > 0 else -1
                    m.vx = m.facing * m.speed
                else:
                    m.wander -= dt
                    if m.wander <= 0:
                        m.wander = random.uniform(1.5, 4.0)
                        m.facing = random.choice([-1, 0, 0, 1])
                    m.vx = m.facing * m.speed * 0.5
                if dist < 34 and m.hit_cd <= 0:
                    self.hurt_player(10)
                    p.knock[0] = 220 if p.x > m.x else -220
                    p.knock[1] = 180
                    m.hit_cd = 1.0
            elif m.kind == "skeleton":
                if light >= 10:
                    m.burning += dt
                    if m.burning > 0.25:
                        m.hp -= 8 * dt * 4
                        m.burning = 0.0
                else:
                    m.burning = max(0.0, m.burning - dt)
                if dist < 560:
                    m.facing = 1 if dx > 0 else -1
                    if dist > 340:
                        m.vx = m.facing * m.speed
                    elif dist < 190:
                        m.vx = -m.facing * m.speed
                    else:
                        m.vx = 0
                    m.shoot_cd -= dt
                    if m.shoot_cd <= 0 and m.on_ground:
                        m.shoot_cd = 2.0
                        t_est = dist / 420.0
                        self.arrows.append({
                            "x": m.x, "y": m.y + 10,
                            "vx": dx / dist * 420,
                            "vy": dy / dist * 420 + 0.5 * 900 * t_est,
                            "life": 5.0,
                        })
                else:
                    m.wander -= dt
                    if m.wander <= 0:
                        m.wander = random.uniform(1.5, 4.0)
                        m.facing = random.choice([-1, 0, 0, 1])
                    m.vx = m.facing * m.speed * 0.4
            elif m.kind == "creeper":
                if dist < 110:
                    m.facing = 1 if dx > 0 else -1
                    m.vx = m.facing * m.speed
                    m.fuse += dt
                else:
                    m.vx *= 0.8
                    m.fuse = max(0.0, m.fuse - dt * 1.5)
                if m.fuse > 1.25:
                    self.explode(int(m.x // TILE), int(m.y // TILE), r=2.6, dmg=45)
                    self.mobs.remove(m)
                    continue
            else:
                if dist < 90:
                    m.facing = 1 if dx > 0 else -1
                    m.vx = m.facing * m.speed
                else:
                    m.wander -= dt
                    if m.wander <= 0:
                        m.wander = random.uniform(2.0, 5.0)
                        m.facing = random.choice([-1, 0, 0, 1])
                    m.vx = m.facing * m.speed

            if m.hp <= 0:
                self.spawn_particles(m.x, m.y, (200, 200, 200), 14)
                if m.kind == "pig":
                    self.add_item(PORKCHOP, random.randint(1, 2))
                self.mobs.remove(m)
                continue

            in_water = self.world.get(tx, ty) == WATER
            if in_water:
                m.vy -= GRAVITY * 0.25 * dt
                m.vy = max(m.vy, -140)
                m.vx *= 0.85
            else:
                m.vy -= GRAVITY * dt
                m.vy = max(m.vy, -1400)
            collide_move(self.world, m, dt)
            if m.hit_wall and m.on_ground and abs(m.vx) > 1:
                m.vy = 420
            if self.world.get(tx, ty) == LAVA:
                m.hp -= 30 * dt

        self.mobs = [m for m in self.mobs if abs(m.x - p.x) < 1600]

    def update_arrows(self, dt):
        p = self.player
        for a in self.arrows:
            a["life"] -= dt
            a["vy"] -= 900 * dt
            a["x"] += a["vx"] * dt
            a["y"] += a["vy"] * dt
            tx, ty = int(a["x"] // TILE), int(a["y"] // TILE)
            if self.world.is_solid(tx, ty):
                self.spawn_particles(a["x"], a["y"], (160, 140, 100), 4, 60)
                a["life"] = 0
            if (p.left <= a["x"] <= p.right and p.bottom <= a["y"] <= p.top
                    and p.hurt_cd <= 0):
                self.hurt_player(8)
                a["life"] = 0
        self.arrows = [a for a in self.arrows if a["life"] > 0]

    def attack_mobs(self):
        wx, wy = self.mouse_world()
        best = None
        for m in self.mobs:
            if m.left <= wx <= m.right and m.bottom <= wy <= m.top:
                best = m
                break
        if best is None:
            return False
        if self.player.attack_cd > 0:
            return True
        self.player.attack_cd = 0.35
        dmg = 30 if self.count_item(SWORD) > 0 else 5
        if self.count_item(SWORD) > 0:
            self.damage_tool(SWORD)
        best.hp -= dmg
        best.vx = 160 if best.x >= self.player.x else -160
        best.vy = max(best.vy, 150)
        self.spawn_particles(best.x, best.y, (200, 60, 60), 8, 120)
        if best.hp <= 0:
            if best.kind == "zombie":
                self.unlock("kill_zombie")
            elif best.kind == "skeleton":
                self.unlock("kill_skeleton")
            elif best.kind == "creeper":
                self.unlock("kill_creeper")
        return True

    # ---------- взрывы и песок ----------

    def explode(self, tx, ty, r=3.2, dmg=60):
        self.shake = 0.5
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                d = math.hypot(dx, dy)
                if d > r:
                    continue
                nx, ny = tx + dx, ty + dy
                kind = self.world.get(nx, ny)
                if kind in (AIR, LAVA, WATER):
                    continue
                if random.random() < max(0.2, 1 - d / (r + 0.5)):
                    if kind == CHEST and (nx, ny) in self.chests:
                        for s in self.chests.pop((nx, ny)):
                            if s:
                                self.add_item(s[0], s[1])
                    if kind in (IRON, COAL, GOLD, DIAMOND):
                        self.add_item(kind)
                    self.world.set(nx, ny, AIR)
        cx, cy = (tx + 0.5) * TILE, (ty + 0.5) * TILE
        self.spawn_particles(cx, cy, (255, 180, 60), 60, 420)
        self.spawn_particles(cx, cy, (120, 120, 120), 40, 300)

        for m in list(self.mobs):
            d = math.hypot(m.x - cx, m.y - cy) / TILE
            if d < r + 1.5:
                m.hp -= int(dmg * (1 - d / (r + 1.5)))
        pd = math.hypot(self.player.x - cx, self.player.y - cy) / TILE
        if pd < r + 1.5:
            self.hurt_player(int(dmg * (1 - pd / (r + 1.5))))

        for dy in range(-int(r) - 1, int(r) + 2):
            for dx in range(-int(r) - 1, int(r) + 2):
                nx, ny = tx + dx, ty + dy
                if self.world.get(nx, ny) == TNT and (nx, ny) != (tx, ty):
                    self.fuse.append({"x": nx, "y": ny,
                                      "t": random.uniform(0.3, 0.6)})
        self.world.recompute_light()
        self.sand_scan = 0.0

    def update_falling_sand(self, dt):
        self.sand_scan -= dt
        if self.sand_scan <= 0:
            self.sand_scan = 0.35
            for ty in range(1, MAP_H):
                for tx in range(MAP_W):
                    if (self.world.get(tx, ty) == SAND
                            and self.world.get(tx, ty - 1) == AIR):
                        self.world.set(tx, ty, AIR)
                        self.falling.append({"x": tx * TILE + TILE / 2,
                                             "y": ty * TILE + TILE / 2,
                                             "vy": 0})
            if self.falling:
                self.world.recompute_light()
        for e in self.falling:
            e["vy"] -= GRAVITY * 0.8 * dt
            ny = e["y"] + e["vy"] * dt
            tx = int(e["x"] // TILE)
            ty_cur = int(ny // TILE)
            below = self.world.get(tx, ty_cur - 1) if ty_cur > 0 else STONE
            if below in SOLID_BLOCKS or below == WATER:
                if self.world.get(tx, ty_cur) == AIR:
                    self.world.set(tx, ty_cur, SAND)
                    self.world.recompute_light()
                e["vy"] = 0
                e["y"] = (ty_cur + 1) * TILE + TILE / 2
                self.falling.remove(e)
                self.spawn_particles(e["x"], e["y"], BLOCK_COLORS[SAND], 4, 60)
            else:
                e["y"] = ny

    # ---------- погода ----------

    def update_weather(self, dt):
        w = self.weather
        w["t"] -= dt
        if w["mode"] == "clear":
            w["mode"] = "snow"
            w["t"] = random.uniform(40, 90)
        else:
            w["mode"] = "clear"
            w["t"] = random.uniform(60, 140)
        target = 1.0 if w["mode"] == "snow" else 0.0
        w["level"] += (target - w["level"]) * min(1.0, dt * 0.4)
        self.lightning = max(0.0, self.lightning - dt * 3.0)
        if w["level"] > 0.6 and random.random() < dt * 0.12:
            self.lightning = 1.0
            cx = self.camera.position[0]
            bx = cx + random.uniform(-SCREEN_WIDTH / 2, SCREEN_WIDTH / 2)
            pts = [(bx, MAP_H * TILE)]
            y = MAP_H * TILE
            x = bx
            while y > 0:
                y -= random.uniform(60, 140)
                x += random.uniform(-40, 40)
                pts.append((x, y))
            self.bolt = pts
            self.shake = max(self.shake, 0.35)

    # ---------- сохранение ----------

    def save_game(self, quiet=False):
        data = {
            "grid": self.world.grid,
            "slots": self.slots,
            "chests": [[x, y, cells] for (x, y), cells in self.chests.items()],
            "player": {"x": self.player.x, "y": self.player.y,
                       "hp": self.player.hp, "hunger": self.player.hunger,
                       "air": self.player.air},
            "spawn": list(self.spawn_point),
            "day_timer": self.day_timer,
            "days": self.days,
            "selected": self.selected,
            "unlocked": sorted(self.unlocked),
            "weather": self.weather,
        }
        try:
            with open(self.save_path, "w", encoding="utf-8") as f:
                json.dump(data, f)
            self.notifications.append({"text": "Мир сохранён (F5)", "life": 2.5})
        except OSError:
            self.notifications.append({"text": "Не удалось сохранить", "life": 2.5})

    def load_game(self):
        if not os.path.exists(self.save_path):
            self.notifications.append({"text": "Сохранения нет", "life": 2.5})
            return
        try:
            with open(self.save_path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, ValueError):
            self.notifications.append({"text": "Файл сохранения повреждён", "life": 2.5})
            return
        self.world.grid = [[int(c) for c in row] for row in data["grid"]]
        self.world.recompute_light()
        self.slots = data.get("slots", [None] * TOTAL_SLOTS)
        self.chests = {(c[0], c[1]): c[2] for c in data.get("chests", [])}
        pl = data.get("player", {})
        p = self.player
        p.x = pl.get("x", p.x)
        p.y = pl.get("y", p.y)
        p.hp = pl.get("hp", 100)
        p.hunger = pl.get("hunger", 20)
        p.air = pl.get("air", 10)
        self.spawn_point = tuple(data.get("spawn", (p.x, p.y)))
        self.day_timer = data.get("day_timer", 0.0)
        self.days = data.get("days", 0)
        self.selected = data.get("selected", 0)
        self.unlocked = set(data.get("unlocked", []))
        self.weather = data.get("weather", self.weather)
        self.mobs = []
        self.arrows = []
        self.falling = []
        self.fuse = []
        self.open_chest = None
        self.inventory_open = False
        self.craft_open = False
        got = set(data.get("achievements", data.get("unlocked", [])))
        self.achievements = set(got)
        self.unlocked = set(got)
        self.camera.position = (p.x, p.y + 40)
        self.notifications.append({"text": "Мир загружен (F9)", "life": 2.5})

    # ---------- добыча ----------

    def break_block(self, mtx, mty, kind):
        self.spawn_particles((mtx + 0.5) * TILE, (mty + 0.5) * TILE,
                             BLOCK_COLORS.get(kind, (255, 255, 255)))
        self.world.set(mtx, mty, AIR)
        self.break_timer = 0.0
        self.break_target = None
        if kind == GRASS:
            self.add_item(DIRT)
        elif kind == LEAVES:
            roll = random.random()
            if roll < 0.15:
                self.add_item(APPLE)
            elif roll < 0.6:
                self.add_item(LEAVES)
        elif kind in (WOOD, SAND, STONE, IRON, COAL, GOLD, DIAMOND, SNOW,
                      PLANKS, TORCH, TNT, BRICK, LADDER, FURNACE):
            self.add_item(kind)
        elif kind == CHEST:
            chest = self.chests.pop((mtx, mty), None)
            if chest:
                for s in chest:
                    if s:
                        self.add_item(*s)
        self.world.recompute_light()

    # ---------- крафт ----------

    def do_craft(self, idx):
        rec = RECIPES[idx]
        if rec.get("furnace") and not self.furnace_near():
            return
        if not all(self.count_item(k) >= v for k, v in rec["ing"].items()):
            return
        for k, v in rec["ing"].items():
            self.consume_item(k, v)
        self.add_item(rec["result"], rec["count"])
        if rec["result"] == PLANKS:
            self.unlock("planks")
        if rec["result"] == PICK_WOOD:
            self.unlock("pick_wood")
        if rec["result"] == PICK_DIAMOND:
            self.unlock("diamond_pick")
        if rec["result"] == SWORD:
            self.unlock("sword")
        if rec["result"] == COOKED:
            self.unlock("cook")

    def on_close(self):
        self.save_game(quiet=True)

    # ---------- основной апдейт ----------

    def on_update(self, dt):
        dt = min(dt, 0.1)

        self.autosave_t += dt
        if self.autosave_t >= 10.0:
            self.autosave_t = 0.0
            self.save_game(quiet=True)
        if self.auth:
            return
        self.day_timer += dt
        new_day = int(self.day_timer * 0.05 / (2 * math.pi) + 0.5)
        if new_day > self.days:
            self.days = new_day
            self.unlock("survive_night")
        self.damage_flash = max(0.0, self.damage_flash - dt * 1.5)
        self.shake = max(0.0, self.shake - dt * 1.2)
        self.player.attack_cd -= dt
        self.player.hurt_cd -= dt
        for n in self.notifications:
            n["life"] -= dt
        self.notifications = [n for n in self.notifications if n["life"] > 0]

        for p in self.particles:
            p["x"] += p["vx"] * dt
            p["y"] += p["vy"] * dt
            p["vy"] -= 500 * dt
            p["life"] -= dt
        self.particles = [p for p in self.particles if p["life"] > 0]

        for f in self.fuse:
            f["t"] -= dt
        for f in [f for f in self.fuse if f["t"] <= 0]:
            self.explode(f["x"], f["y"])
        self.fuse = [f for f in self.fuse if f["t"] > 0]

        self.spawn_timer -= dt
        if self.spawn_timer <= 0:
            self.spawn_timer = 1.5
            self.try_spawn_mob()
        self.update_mobs(dt)
        self.update_arrows(dt)
        self.update_falling_sand(dt)
        self.update_weather(dt)

        for c in self.clouds:
            c["x"] += c["v"] * dt
            if c["x"] > MAP_W * TILE + 400:
                c["x"] = -400

        p = self.player
        p.knock[0] *= 0.85
        p.knock[1] *= 0.8
        if p.knock[1] < 5:
            p.knock[1] = 0

        for n in self.ach_notifs:
            n[1] += dt
        self.ach_notifs = [n for n in self.ach_notifs if n[1] < 5]

        if self.inventory_open or self.craft_open or self.open_chest or p.hp <= 0:
            return

        move = 0
        if arcade.key.A in self.keys or arcade.key.LEFT in self.keys:
            move -= 1
            p.facing = -1
        if arcade.key.D in self.keys or arcade.key.RIGHT in self.keys:
            move += 1
            p.facing = 1
        up = (arcade.key.W in self.keys or arcade.key.SPACE in self.keys
              or arcade.key.UP in self.keys)
        down = (arcade.key.S in self.keys or arcade.key.DOWN in self.keys)
        shift = arcade.key.LSHIFT in self.keys or arcade.key.RSHIFT in self.keys

        tx, ty = int(p.x // TILE), int(p.y // TILE)
        p.in_water = self.world.get(tx, ty) == WATER
        p.head_water = self.world.get(tx, int((p.y + p.h * 0.4) // TILE)) == WATER
        p.on_ladder = self.world.get(tx, ty) == LADDER or \
                      self.world.get(tx, int((p.y + p.h * 0.4) // TILE)) == LADDER
        p.sprinting = bool(shift and move != 0 and p.hunger > 3 and not p.in_water)

        speed = MOVE_SPEED * (SPRINT_MULT if p.sprinting else 1.0)

        if p.on_ladder:
            p.vx = move * MOVE_SPEED * 0.6
            p.vy = 240 * up - 240 * down
        elif p.in_water:
            p.vx = move * speed * 0.6
            if up:
                p.vy = 260
            p.vy -= GRAVITY * 0.3 * dt
            p.vy = max(p.vy, -160)
        else:
            p.vx = move * speed
            if up and p.on_ground:
                p.vy = JUMP_SPEED
                p.on_ground = False
            p.vy -= GRAVITY * dt
            p.vy = max(p.vy, -1400)

        p.vx += p.knock[0]
        if p.knock[1] > 0:
            p.vy += p.knock[1]
            p.knock[1] = 0

        impact = collide_move(self.world, p, dt)
        if impact > 900 and not p.in_water:
            self.hurt_player(int((impact - 900) / 30))

        if abs(p.vx) > 1 and p.on_ground:
            p.walk_timer += dt
            if p.walk_timer > 0.1:
                p.walk_timer = 0
                p.anim_frame = (p.anim_frame + 1) % 2
        else:
            p.anim_frame = 0

        # голод и регенерация
        p.hunger -= (0.09 if p.sprinting else 0.045) * dt
        if p.hunger < 0:
            p.hunger = 0
        if p.hunger >= 16 and p.hp < 100:
            p.hp = min(100, p.hp + 2.0 * dt)
            p.hunger = max(0, p.hunger - 0.02 * dt)
        if p.hunger <= 0:
            p.hp -= 5 * dt
            if p.hp <= 0:
                self.respawn()

        if p.head_water:
            p.air -= dt
            if p.air <= 0:
                self.hurt_player(10 * dt * 3)
        else:
            p.air = min(10.0, p.air + dt * 4)

        lava_touch = (self.world.get(tx, ty) == LAVA
                      or self.world.get(tx, int(p.top // TILE)) == LAVA)
        if lava_touch:
            self.hurt_player(30 * dt)

        if arcade.MOUSE_BUTTON_LEFT in self.mouse_buttons:
            if not self.attack_mobs():
                mtx, mty = self.tile_at_mouse()
                if 0 <= mtx < MAP_W and 0 <= mty < MAP_H:
                    kind = self.world.get(mtx, mty)
                    if kind == TNT:
                        if self.break_target != (mtx, mty):
                            self.fuse.append({"x": mtx, "y": mty, "t": 3.0})
                            self.break_target = None
                            self.break_timer = 0.0
                    elif kind != AIR and BREAK_TIME.get(kind, 1) < 100:
                        if self.break_target == (mtx, mty):
                            self.break_timer += dt
                        else:
                            self.break_target = (mtx, mty)
                            self.break_timer = 0.0
                        need = BREAK_TIME.get(kind, 1.0) / PICK_MULT[self.best_pick()]
                        if self.break_timer >= need:
                            self.break_block(mtx, mty, kind)
                    else:
                        self.break_target = None
                        self.break_timer = 0.0
        else:
            self.break_target = None
            self.break_timer = 0.0

        cam_x, cam_y = self.camera.position
        target_x = p.x
        target_y = p.y + 40
        half_w = self.camera.viewport_width / 2
        half_h = self.camera.viewport_height / 2
        target_x = max(half_w, min(MAP_W * TILE - half_w, target_x))
        target_y = max(half_h, min(MAP_H * TILE - half_h, target_y))
        nx = (1 - CAMERA_LERP) * cam_x + CAMERA_LERP * target_x
        ny = (1 - CAMERA_LERP) * cam_y + CAMERA_LERP * target_y
        self.camera.position = (nx, ny)

    # ---------- отрисовка ----------

    def draw_block(self, kind, x, y, size, tx=0, ty=0):
        r = random.Random(tx * 100003 + ty * 9176 + kind)
        base = color_rgb(BLOCK_COLORS[kind])

        if kind == GLASS:
            arcade.draw_lrbt_rectangle_filled(x, x + size, y, y + size,
                                              (190, 220, 240, 70))
            arcade.draw_lrbt_rectangle_outline(x, x + size, y, y + size,
                                               (220, 235, 250), 1)
            return
        if kind == TORCH:
            arcade.draw_lrbt_rectangle_filled(x + size / 2 - 2, x + size / 2 + 2,
                                              y, y + size * 0.55, (240, 240, 230))
            fl = 0.85 + 0.3 * abs(math.sin(self.elapsed_time * 9 + tx * 2.1))
            arcade.draw_circle_filled(x + size / 2, y + size * 0.65,
                                      6 * fl, (255, 160, 60))
            arcade.draw_circle_filled(x + size / 2, y + size * 0.68,
                                      3 * fl, (255, 240, 170))
            # снежинка-искра
            if int(self.elapsed_time * 3 + tx) % 4 == 0:
                arcade.draw_circle_filled(x + size / 2 + 6, y + size * 0.8, 1.5,
                                          (255, 255, 255, 180))
            return

        if kind == WATER:
            arcade.draw_lrbt_rectangle_filled(x, x + size, y, y + size,
                                              (60, 140, 220, 170))
            for i in range(3):
                wy = y + 8 + i * 10 + 3 * math.sin(self.elapsed_time * 2
                                                   + tx * 0.7 + i)
                arcade.draw_line(x + 2, wy, x + size - 2, wy,
                                 (140, 200, 255, 150), 2)
            return
        if kind == LAVA:
            arcade.draw_lrbt_rectangle_filled(x, x + size, y, y + size, base)
            for _ in range(3):
                lx, ly = r.uniform(6, size - 6), r.uniform(6, size - 6)
                arcade.draw_circle_filled(x + lx, y + ly,
                                          r.uniform(2, 5) *
                                          (0.8 + 0.4 * abs(math.sin(
                                              self.elapsed_time * 5 + lx))),
                                          (255, 200, 80))
            return
        if kind == LADDER:
            arcade.draw_lrbt_rectangle_filled(x + 6, x + 11, y, y + size, base)
            arcade.draw_lrbt_rectangle_filled(x + size - 11, x + size - 6,
                                              y, y + size, base)
            for i in range(3):
                ry = y + size * (i + 0.6) / 3.4
                arcade.draw_lrbt_rectangle_filled(x + 6, x + size - 6,
                                                  ry, ry + 5, base)
            return
        if kind == CHEST:
            pad = size * 0.05
            arcade.draw_lrbt_rectangle_filled(x + pad, x + size - pad, y + pad,
                                              y + size - pad, (200, 40, 40))
            arcade.draw_lrbt_rectangle_filled(x + pad, x + size - pad, y + size * 0.45,
                                              y + size - pad, (230, 60, 60))
            # ленточка
            arcade.draw_lrbt_rectangle_filled(x + size / 2 - 3, x + size / 2 + 3,
                                              y + pad, y + size - pad, (255, 215, 80))
            arcade.draw_lrbt_rectangle_filled(x + pad, x + size - pad,
                                              y + size / 2 - 3, y + size / 2 + 3,
                                              (255, 215, 80))
            # бантик
            arcade.draw_circle_filled(x + size / 2 - 6, y + size - 6, 4, (255, 215, 80))
            arcade.draw_circle_filled(x + size / 2 + 6, y + size - 6, 4, (255, 215, 80))
            arcade.draw_circle_filled(x + size / 2, y + size - 6, 3, (255, 240, 150))
            return
        if kind == FURNACE:
            arcade.draw_lrbt_rectangle_filled(x, x + size, y, y + size, base)
            pad = size * 0.15
            arcade.draw_lrbt_rectangle_filled(x + pad, x + size - pad, y + pad,
                                              y + size * 0.45, (60, 55, 55))
            fh = (math.sin(self.elapsed_time * 7 + tx) + 1) / 2
            arcade.draw_lrbt_rectangle_filled(x + pad * 1.6, x + size - pad * 1.6,
                                              y + pad * 1.4,
                                              y + size * 0.2 + size * 0.35 * fh,
                                              (255, 140 + int(60 * fh), 30))
            return

        arcade.draw_lrbt_rectangle_filled(x, x + size, y, y + size, base)
        sway = math.sin(self.elapsed_time * 1.6 + tx * 0.5) * 1.2

        if kind == DIRT:
            for _ in range(6):
                dx, dy = r.uniform(4, size - 8), r.uniform(4, size - 8)
                arcade.draw_circle_filled(x + dx, y + dy, r.uniform(1.5, 3.5),
                                          (110, 78, 52))
        elif kind == GRASS:
            arcade.draw_lrbt_rectangle_filled(x, x + size, y + size - 10,
                                              y + size, (70, 140, 55))
            # снежная шапка
            arcade.draw_lrbt_rectangle_filled(x, x + size, y + size - 4,
                                              y + size + 2, (245, 250, 255))
            for _ in range(5):
                gx = r.uniform(2, size - 4)
                arcade.draw_line(x + gx, y + size - 6,
                                 x + gx + r.uniform(-2, 2) + sway,
                                 y + size + r.uniform(0, 3), (70, 140, 55), 2)
        elif kind == STONE:
            for _ in range(4):
                cx, cy = r.uniform(6, size - 6), r.uniform(6, size - 6)
                arcade.draw_line(cx - 6, cy, cx + 6, cy + r.uniform(-3, 3),
                                 (100, 100, 105), 1)
        elif kind == WOOD:
            arcade.draw_lrbt_rectangle_filled(x + 4, x + size - 4, y, y + size,
                                              (95, 62, 30))
            for _ in range(4):
                vx = r.uniform(6, size - 6)
                arcade.draw_line(vx, y + 2, vx, y + size - 2, (140, 95, 50), 2)
        elif kind == PLANKS:
            for i in range(3):
                ly = y + size / 3 * (i + 0.5)
                arcade.draw_line(x + 2, ly, x + size - 2, ly, (130, 92, 48), 1)
        elif kind == LEAVES:
            for _ in range(7):
                lx, ly = r.uniform(4, size - 4), r.uniform(4, size - 4)
                arcade.draw_circle_filled(x + lx + sway, y + ly,
                                          r.uniform(2, 4), (30, 100, 50))
            for _ in range(4):
                lx, ly = r.uniform(4, size - 4), r.uniform(4, size - 4)
                arcade.draw_circle_filled(x + lx + sway, y + ly,
                                          r.uniform(1, 2.5), (90, 170, 110))
            # ёлочные игрушки (только для достаточно крупных блоков)
            if size >= 30:
                toy_cols = [(230, 60, 60), (255, 210, 80), (120, 200, 255), (255, 150, 200)]
                for i in range(2):
                    lx = r.uniform(8, size - 8)
                    ly = r.uniform(8, size - 8)
                    col = toy_cols[(tx * 7 + ty * 13 + i) % len(toy_cols)]
                    arcade.draw_circle_filled(x + lx + sway, y + ly, 3.2, col)
                    arcade.draw_circle_filled(x + lx + sway - 1, y + ly + 1, 1.2,
                                              (255, 255, 255))
        elif kind == IRON:
            for _ in range(4):
                ix, iy = r.uniform(6, size - 10), r.uniform(6, size - 10)
                arcade.draw_circle_filled(x + ix, y + iy, 3.5, (190, 190, 210))
                arcade.draw_circle_filled(x + ix, y + iy, 1.5, (240, 240, 255))
        elif kind == BRICK:
            arcade.draw_lrbt_rectangle_outline(x, x + size, y, y + size,
                                               (90, 40, 30), 2)
            arcade.draw_line(x, y + size / 2, x + size, y + size / 2,
                             (90, 40, 30), 2)
            arcade.draw_line(x + size / 2, y + size / 2, x + size / 2, y + size,
                             (90, 40, 30), 2)
            arcade.draw_line(x + size / 4, y, x + size / 4, y + size / 2,
                             (90, 40, 30), 2)
            arcade.draw_line(x + size * 0.75, y, x + size * 0.75, y + size / 2,
                             (90, 40, 30), 2)
        elif kind == SAND:
            for _ in range(5):
                dx, dy = r.uniform(4, size - 6), r.uniform(4, size - 6)
                arcade.draw_circle_filled(x + dx, y + dy, r.uniform(1, 2.5),
                                          (195, 172, 115))
        elif kind == SNOW:
            arcade.draw_lrbt_rectangle_filled(x, x + size, y + size - 6,
                                              y + size, (255, 255, 255))
            arcade.draw_circle_filled(x + size * 0.3, y + size * 0.4, 2,
                                      (250, 252, 255))
        elif kind == COAL:
            for _ in range(4):
                cx, cy = r.uniform(5, size - 8), r.uniform(5, size - 8)
                arcade.draw_circle_filled(x + cx, y + cy, r.uniform(2, 3.5),
                                          (20, 20, 24))
        elif kind == GOLD:
            for _ in range(4):
                gx, gy = r.uniform(5, size - 8), r.uniform(5, size - 8)
                arcade.draw_circle_filled(x + gx, y + gy, r.uniform(2, 3.5),
                                          (255, 220, 90))
                arcade.draw_circle_filled(x + gx, y + gy, 1, (255, 250, 200))
        elif kind == DIAMOND:
            for _ in range(4):
                gx, gy = r.uniform(5, size - 8), r.uniform(5, size - 8)
                arcade.draw_circle_filled(x + gx, y + gy, r.uniform(2, 3.5),
                                          (120, 230, 230))
                arcade.draw_circle_filled(x + gx, y + gy, 1, (220, 255, 255))
        elif kind == TNT:
            arcade.draw_lrbt_rectangle_filled(x, x + size, y + size * 0.4,
                                              y + size * 0.6, (240, 240, 240))
            arcade.draw_text("TNT", x + size / 2, y + size * 0.42, (60, 30, 30),
                             10, anchor_x="center", anchor_y="center", bold=True)

    def draw_item_icon(self, kind, x, y, size, tx=0, ty=0):
        if kind in BLOCK_COLORS:
            self.draw_block(kind, x, y, size, tx, ty)
            return
        cx, cy = x + size / 2, y + size / 2
        s = size / 40.0
        if kind in (PICK_WOOD, PICK_STONE, PICK_IRON, PICK_DIAMOND):
            col = {PICK_WOOD: (140, 95, 50), PICK_STONE: (120, 120, 125),
                   PICK_IRON: (200, 200, 215), PICK_DIAMOND: (90, 220, 220)}[kind]
            arcade.draw_line(cx - 10 * s, cy - 12 * s, cx + 8 * s, cy + 10 * s,
                             (110, 75, 40), 4 * s)
            arcade.draw_line(cx - 8 * s, cy + 8 * s, cx + 10 * s, cy + 8 * s,
                             col, 4 * s)
            arcade.draw_line(cx + 10 * s, cy + 8 * s, cx + 12 * s, cy - 2 * s,
                             col, 4 * s)
            arcade.draw_line(cx - 8 * s, cy + 8 * s, cx - 10 * s, cy - 2 * s,
                             col, 4 * s)
        elif kind == SWORD:
            arcade.draw_line(cx - 10 * s, cy - 12 * s, cx + 8 * s, cy + 10 * s,
                             (210, 215, 230), 5 * s)
            arcade.draw_line(cx - 14 * s, cy - 2 * s, cx - 6 * s, cy - 10 * s,
                             (110, 75, 40), 3 * s)
        elif kind == STICK:
            arcade.draw_line(cx - 8 * s, cy - 10 * s, cx + 8 * s, cy + 10 * s,
                             (140, 95, 50), 4 * s)
        elif kind in (APPLE, APPLE_GOLDEN):
            col = (220, 40, 40) if kind == APPLE else (255, 215, 80)
            arcade.draw_circle_filled(cx, cy, 9 * s, col)
            arcade.draw_line(cx, cy + 9 * s, cx + 2 * s, cy + 13 * s,
                             (100, 70, 40), 2 * s)
        elif kind == PORKCHOP:
            arcade.draw_ellipse_filled(cx, cy, 18 * s, 12 * s, (235, 140, 150))
            arcade.draw_ellipse_filled(cx - 3 * s, cy, 9 * s, 7 * s,
                                       (250, 200, 205))
        elif kind == COOKED:
            arcade.draw_ellipse_filled(cx, cy, 18 * s, 12 * s, (170, 100, 55))
            arcade.draw_ellipse_filled(cx - 3 * s, cy, 9 * s, 7 * s,
                                       (200, 135, 80))

    def draw_heart(self, x, y, r, color, outline=False):
        if outline:
            arcade.draw_circle_filled(x - r * 0.5, y + r * 0.5, r * 0.55,
                                      (60, 20, 20))
            arcade.draw_circle_filled(x + r * 0.5, y + r * 0.5, r * 0.55,
                                      (60, 20, 20))
            arcade.draw_polygon_filled([(x - r * 1.0, y + r * 0.1),
                                        (x + r * 1.0, y + r * 0.1),
                                        (x, y - r)], (60, 20, 20))
            return
        arcade.draw_circle_filled(x - r * 0.5, y + r * 0.5, r * 0.55, color)
        arcade.draw_circle_filled(x + r * 0.5, y + r * 0.5, r * 0.55, color)
        arcade.draw_polygon_filled([(x - r * 1.0, y + r * 0.1),
                                    (x + r * 1.0, y + r * 0.1),
                                    (x, y - r)], color)

    def draw_steve(self, p):
        x, f, w = p.x, p.facing, p.w
        skin = (240, 200, 150)
        hair = (80, 50, 30)
        shirt = (0, 170, 200)
        pants = (60, 60, 160)
        shoes = (80, 50, 30)

        arcade.draw_ellipse_filled(x, p.bottom - 2, w * 1.1, 6, (0, 0, 0, 60))

        step = 4 if p.anim_frame == 0 else -4
        leg_w = w / 2 - 2
        leg_h = p.h * 0.38
        arcade.draw_lrbt_rectangle_filled(p.left + 2, p.left + 2 + leg_w,
                                          p.bottom, p.bottom + leg_h + step, pants)
        arcade.draw_lrbt_rectangle_filled(p.right - 2 - leg_w, p.right - 2,
                                          p.bottom, p.bottom + leg_h - step, pants)
        arcade.draw_lrbt_rectangle_filled(p.left + 2, p.left + 2 + leg_w,
                                          p.bottom - 4, p.bottom + 6 + step, shoes)
        arcade.draw_lrbt_rectangle_filled(p.right - 2 - leg_w, p.right - 2,
                                          p.bottom - 4, p.bottom + 6 - step, shoes)

        body_bottom = p.bottom + leg_h
        body_top = p.top - 16
        arcade.draw_lrbt_rectangle_filled(p.left + 2, p.right - 2,
                                          body_bottom, body_top, shirt)

        arm_w = 6
        swing = 4 if p.anim_frame == 0 else -4
        arcade.draw_lrbt_rectangle_filled(p.left - arm_w + 1, p.left + 1,
                                          body_bottom + swing, body_top + swing,
                                          shirt)
        arcade.draw_lrbt_rectangle_filled(p.right - 1, p.right + arm_w - 1,
                                          body_bottom - swing, body_top - swing,
                                          shirt)
        arcade.draw_lrbt_rectangle_filled(p.left - arm_w + 1, p.left + 1,
                                          body_bottom + swing - 6,
                                          body_bottom + swing, skin)
        arcade.draw_lrbt_rectangle_filled(p.right - 1, p.right + arm_w - 1,
                                          body_bottom - swing - 6,
                                          body_bottom - swing, skin)

        s = self.slots[self.selected]
        if s:
            hx = p.right + arm_w + 2 if f > 0 else p.left - arm_w - 16
            self.draw_item_icon(s[0], hx, body_bottom + swing - 4, 14, 77, 77)

        head_w, head_h = w - 4, 16
        head_x1, head_x2 = x - head_w / 2, x + head_w / 2
        head_y1, head_y2 = body_top, body_top + head_h
        arcade.draw_lrbt_rectangle_filled(head_x1, head_x2, head_y1, head_y2, skin)
        arcade.draw_lrbt_rectangle_filled(head_x1, head_x2, head_y2 - 5, head_y2, hair)
        arcade.draw_lrbt_rectangle_filled(head_x1, head_x1 + 4, head_y1, head_y2, hair)
        arcade.draw_lrbt_rectangle_filled(head_x2 - 4, head_x2, head_y1, head_y2, hair)

        eye_y = head_y1 + head_h / 2 + 1
        arcade.draw_lrbt_rectangle_filled(x - 2, x + 2, eye_y, eye_y + 4,
                                          (255, 255, 255))
        if f == 1:
            arcade.draw_lrbt_rectangle_filled(x + 2, x + 5, eye_y, eye_y + 4,
                                              (40, 80, 200))
        else:
            arcade.draw_lrbt_rectangle_filled(x - 5, x - 2, eye_y, eye_y + 4,
                                              (40, 80, 200))
        arcade.draw_lrbt_rectangle_filled(x - 4, x + 4, head_y1 + 3, head_y1 + 5,
                                          (180, 100, 90))
        arcade.draw_polygon_filled([
            (head_x1 - 2, head_y2),
            (head_x2 + 2, head_y2),
            (x + 2, head_y2 + 14),
        ], (200, 40, 40))
        arcade.draw_circle_filled(x + 2, head_y2 + 16, 4, (255, 255, 255))
        arcade.draw_lrbt_rectangle_filled(head_x1 - 4, head_x2 + 4,
                                          head_y2 - 3, head_y2 + 2, (255, 255, 255))

    def draw_mob(self, m):
        if m.kind == "zombie":
            body, skin, pants = (70, 140, 80), (90, 170, 100), (50, 60, 90)
        elif m.kind == "skeleton":
            body, skin, pants = (225, 225, 215), (235, 235, 225), (200, 200, 190)
        elif m.kind == "creeper":
            fl = m.fuse / 1.25
            base = (70, 160, 70)
            body = tuple(int(base[i] + (255 - base[i]) * fl) for i in range(3))
            skin, pants = body, body
        else:
            body, skin, pants = (235, 160, 170), (245, 180, 190), (235, 160, 170)
        f = m.facing
        step = 3 if (abs(m.vx) > 5 and int(self.elapsed_time * 6) % 2 == 0) else -3

        arcade.draw_ellipse_filled(m.x, m.bottom - 2, m.w * 1.1, 6, (0, 0, 0, 60))

        if m.kind in ("zombie", "skeleton"):
            leg_h = m.h * 0.35
            arcade.draw_lrbt_rectangle_filled(m.left + 2, m.left + m.w / 2 - 1,
                                              m.bottom, m.bottom + leg_h, pants)
            arcade.draw_lrbt_rectangle_filled(m.right - m.w / 2 + 1, m.right - 2,
                                              m.bottom, m.bottom + leg_h, pants)
            bb = m.bottom + leg_h
            bt = m.top - 14
            arcade.draw_lrbt_rectangle_filled(m.left + 1, m.right - 1, bb, bt, body)
            if m.kind == "zombie":
                reach = 8 * f
                arcade.draw_lrbt_rectangle_filled(
                    m.right - 2 if f > 0 else m.left - 8,
                    m.right + 8 if f > 0 else m.left + 2,
                    bt - 4, bt + 6, skin)
            else:
                bow_x = m.right + 6 if f > 0 else m.left - 6
                arcade.draw_line(bow_x, bt - 2, bow_x, bt + 10, (110, 75, 40), 2)
                arcade.draw_line(bow_x, bt - 2, bow_x - 5 * f, bt + 4,
                                 (230, 230, 220), 1)
                arcade.draw_line(bow_x, bt + 10, bow_x - 5 * f, bt + 4,
                                 (230, 230, 220), 1)
            hw = m.w - 2
            hx1, hx2 = m.x - hw / 2, m.x + hw / 2
            hy1, hy2 = bt, m.top
            arcade.draw_lrbt_rectangle_filled(hx1, hx2, hy1, hy2, skin)
            arcade.draw_lrbt_rectangle_filled(hx1, hx2, hy2 - 4, hy2,
                                              (40, 70, 40) if m.kind == "zombie"
                                              else (180, 180, 170))
            eye_y = hy1 + 4
            if f > 0:
                eyes = ((hx1 + 5, hx1 + 9), (hx1 + 12, hx1 + 16))
            else:
                eyes = ((hx2 - 16, hx2 - 12), (hx2 - 9, hx2 - 5))
            eye_col = (30, 30, 30) if m.kind == "zombie" else (60, 60, 70)
            for ex in eyes:
                arcade.draw_lrbt_rectangle_filled(ex[0], ex[1], eye_y, eye_y + 3,
                                                  eye_col)
            if m.burning > 0:
                arcade.draw_circle_filled(m.x, m.top + 6, 5, (255, 150, 40, 150))
        elif m.kind == "creeper":
            arcade.draw_lrbt_rectangle_filled(m.left + 2, m.left + 9, m.bottom,
                                              m.bottom + 12, (60, 130, 60))
            arcade.draw_lrbt_rectangle_filled(m.right - 9, m.right - 2, m.bottom,
                                              m.bottom + 12, (60, 130, 60))
            arcade.draw_lrbt_rectangle_filled(m.left + 2, m.right - 2,
                                              m.bottom + 10, m.top - 12, body)
            hx1, hx2 = m.x - m.w / 2 + 2, m.x + m.w / 2 - 2
            hy1, hy2 = m.top - 14, m.top
            arcade.draw_lrbt_rectangle_filled(hx1, hx2, hy1, hy2, skin)
            eye_y = hy2 - 8
            arcade.draw_lrbt_rectangle_filled(m.x - 8, m.x - 4, eye_y, eye_y + 4,
                                              (20, 40, 20))
            arcade.draw_lrbt_rectangle_filled(m.x + 4, m.x + 8, eye_y, eye_y + 4,
                                              (20, 40, 20))
            arcade.draw_lrbt_rectangle_filled(m.x - 3, m.x + 3, hy1 + 2, hy1 + 7,
                                              (20, 40, 20))
            if m.fuse > 0 and int(self.elapsed_time * 10) % 2 == 0:
                arcade.draw_lrbt_rectangle_outline(m.x - m.w / 2, m.x + m.w / 2,
                                                   m.bottom, m.top,
                                                   (255, 255, 255), 2)
        else:
            arcade.draw_lrbt_rectangle_filled(m.left + 4, m.left + 10, m.bottom,
                                              m.bottom + 10 + step, (210, 130, 140))
            arcade.draw_lrbt_rectangle_filled(m.right - 10, m.right - 4, m.bottom,
                                              m.bottom + 10 - step, (210, 130, 140))
            arcade.draw_lrbt_rectangle_filled(m.left + 2, m.right - 8,
                                              m.bottom + 8, m.top - 4, body)
            head_x = m.right - 6 if f > 0 else m.left - 4
            arcade.draw_lrbt_rectangle_filled(head_x - 6, head_x + 8,
                                              m.bottom + 8, m.top - 6, skin)
            snout_x = m.right + 2 if f > 0 else m.left - 8
            arcade.draw_lrbt_rectangle_filled(snout_x, snout_x + 6,
                                              m.bottom + 12, m.bottom + 18,
                                              (250, 150, 160))
            eye = m.right - 2 if f > 0 else m.left + 2
            arcade.draw_circle_filled(eye, m.top - 10, 1.5, (30, 30, 30))

    def draw_sky_elements(self, cam_x):
        day = (math.sin(self.day_timer * 0.05) + 1) / 2
        night_a = max(0.0, (0.35 - day) / 0.35)

        # затемняем небо ночью
        if night_a > 0:
            arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT,
                                              (8, 12, 34, int(200 * night_a)))

        # звёзды
        if night_a > 0:
            for (sx, sy, sr, ph) in self.stars:
                tw = 0.5 + 0.5 * math.sin(self.elapsed_time * 2 + ph)
                arcade.draw_circle_filled(sx, sy, sr,
                                          (255, 255, 230, int(220 * night_a * tw)))

        # солнце / луна
        ang = self.day_timer * 0.05
        sx = SCREEN_WIDTH / 2 + math.cos(ang) * 420
        sy = 360 + math.sin(ang) * 320
        if day > 0.35:
            # солнце с лучами
            arcade.draw_circle_filled(sx, sy, 30, (255, 240, 180))
            for i in range(12):
                a = self.elapsed_time * 0.6 + i * math.tau / 12
                arcade.draw_line(sx + math.cos(a) * 38, sy + math.sin(a) * 38,
                                 sx + math.cos(a) * 52, sy + math.sin(a) * 52,
                                 (255, 235, 150, 180), 3)
        else:
            # луна-полумесяц
            arcade.draw_circle_filled(sx, sy, 26, (220, 228, 245))
            arcade.draw_circle_filled(sx + 10, sy + 6, 22,
                                      (20, 25, 50))

    def draw_clouds(self):
        snow = self.weather["level"]
        for c in self.clouds:
            alpha = int(120 + 90 * snow)
            col = (int(235 - 40 * snow), int(240 - 40 * snow),
                   int(255 - 20 * snow), alpha)
            arcade.draw_ellipse_filled(c["x"], c["y"], c["w"], c["w"] * 0.22, col)
            arcade.draw_ellipse_filled(c["x"] - c["w"] * 0.25, c["y"] - 8,
                                       c["w"] * 0.55, c["w"] * 0.18, col)
            arcade.draw_ellipse_filled(c["x"] + c["w"] * 0.3, c["y"] - 6,
                                       c["w"] * 0.45, c["w"] * 0.15, col)

    def draw_snow(self):
        snow = self.weather["level"]
        if snow < 0.05:
            return
        for f in self.snowflakes:
            f["y"] -= f["vy"] * snow * (1 / 60)
            f["x"] += (f["vx"] + math.sin(self.elapsed_time * 2 + f["ph"]) * 18) * (1 / 60)
            if f["y"] < -5:
                f["y"] = SCREEN_HEIGHT + 5
                f["x"] = random.uniform(0, SCREEN_WIDTH)
            if f["x"] < -5:
                f["x"] = SCREEN_WIDTH + 5
            elif f["x"] > SCREEN_WIDTH + 5:
                f["x"] = -5
            arcade.draw_circle_filled(f["x"], f["y"], f["r"],
                                      (255, 255, 255, int(220 * snow)))

    def draw_lightning(self):
        if self.lightning <= 0:
            return
        if self.lightning > 0.6 and self.bolt:
            arcade.draw_line_strip(self.bolt, (255, 240, 200), 3)
        arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT,
                                          (255, 240, 200, int(90 * self.lightning)))

    def draw_hud(self):
        p = self.player
        # сердца
        arcade.draw_lrbt_rectangle_outline(6, SCREEN_WIDTH - 6, 6, SCREEN_HEIGHT - 6,
                                           (255, 215, 120, 120), 2)
        for i in range(10):
            hx = 40 + i * 24
            hy = SCREEN_HEIGHT - 36
            if p.hp >= (i + 1) * 10:
                self.draw_heart(hx, hy, 8, (220, 40, 40))
            elif p.hp > i * 10:
                self.draw_heart(hx, hy, 8, (220, 40, 40))
                self.draw_heart(hx, hy, 5, (60, 20, 20))
            else:
                self.draw_heart(hx, hy, 8, (60, 20, 20))
        # окорочка голода
        for i in range(10):
            gx = SCREEN_WIDTH - 40 - i * 24
            gy = SCREEN_HEIGHT - 36
            filled = p.hunger >= (i + 1) * 2
            col = (200, 120, 60) if filled else (70, 50, 40)
            arcade.draw_ellipse_filled(gx + 3, gy + 3, 8, 11, col)
            arcade.draw_line(gx - 5, gy - 7, gx - 1, gy - 1,
                             (230, 210, 180) if filled else (110, 100, 90), 3)
        # пузыри воздуха
        if p.head_water or p.air < 10:
            for i in range(10):
                bx = 40 + i * 20
                by = SCREEN_HEIGHT - 66
                if p.air >= i + 1:
                    arcade.draw_circle_filled(bx, by, 6, (100, 170, 250, 220))
                    arcade.draw_circle_filled(bx - 2, by + 2, 2,
                                              (220, 240, 255, 220))
        day = (math.sin(self.day_timer * 0.05) + 1) / 2
        phase = "День" if day > 0.5 else "Ночь"
        wtxt = "  ❄ снег" if self.weather["level"] > 0.4 else ""
        arcade.draw_text(f"День {self.days + 1}  |  {phase}{wtxt}",
                         SCREEN_WIDTH - 30, SCREEN_HEIGHT - 36,
                         (255, 255, 255, 220), 14, anchor_x="right",
                         anchor_y="center")

        pk = self.best_pick()
        sw = self.best_sword()
        s = self.slots[self.selected]
        held = ITEM_NAMES.get(s[0], "") if s else "пусто"
        txt = f"В руке: {held}"
        if pk:
            txt += f"  |  лучшая кирка: {ITEM_NAMES[pk]}"
        arcade.draw_text(txt, 30, SCREEN_HEIGHT - 70,
                         (255, 255, 255, 220), 13, anchor_x="left",
                         anchor_y="center")
        meal = self.best_meal()
        if meal:
            arcade.draw_text(f"F — съесть: {ITEM_NAMES[meal]}",
                             30, SCREEN_HEIGHT - 92, (255, 255, 255, 220), 13,
                             anchor_x="left", anchor_y="center")

        if self.ach_notifs:
            for i, item in enumerate(self.ach_notifs):
                text, t = item[0], item[1]
                a = min(1.0, t * 3.0, (5 - t) * 2.0 + 0.5)
                if a <= 0:
                    continue
                cy = SCREEN_HEIGHT - 60 - i * 64
                arcade.draw_lrbt_rectangle_filled(SCREEN_WIDTH / 2 - 190,
                                                  SCREEN_WIDTH / 2 + 190,
                                                  cy - 22, cy + 22,
                                                  (200, 40, 40, int(220 * a)))
                arcade.draw_lrbt_rectangle_filled(SCREEN_WIDTH / 2 - 190,
                                                  SCREEN_WIDTH / 2 + 190,
                                                  cy - 3, cy + 3,
                                                  (255, 215, 80, int(240 * a)))
                arcade.draw_lrbt_rectangle_outline(SCREEN_WIDTH / 2 - 190,
                                                   SCREEN_WIDTH / 2 + 190,
                                                   cy - 22, cy + 22,
                                                   (255, 215, 120, int(255 * a)), 2)
                arcade.draw_text("🎁 " + text, SCREEN_WIDTH / 2, cy,
                                 (255, 245, 220, int(255 * a)), 15,
                                 anchor_x="center", anchor_y="center", bold=True)

        if self.damage_flash > 0:
            arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT,
                                              (200, 20, 20,
                                               int(90 * self.damage_flash)))

    def draw_hotbar(self):
        hb_w = hb_h = 56
        total = HOTBAR_SLOTS * hb_w + (HOTBAR_SLOTS - 1) * 6
        start_x = (SCREEN_WIDTH - total) / 2
        for i in range(HOTBAR_SLOTS):
            x = start_x + i * (hb_w + 6)
            y = 16
            s = self.slots[i]
            if s:
                self.draw_item_icon(s[0], x + 8, y + 8, hb_w - 16, i, 0)
                if s[1] > 1:
                    arcade.draw_text(str(s[1]), x + hb_w - 4, y + hb_h - 14,
                                     arcade.color.WHITE, 11, anchor_x="right",
                                     bold=True)
                if s[2]:
                    frac = s[2] / TOOL_DUR.get(s[0], 100)
                    bw = int((hb_w - 8) * max(0.0, frac))
                    arcade.draw_lrbt_rectangle_filled(x + 4, x + 4 + (hb_w - 8),
                                                      y + 4, y + 8, (40, 40, 40))
                    if bw > 0:
                        col = (90, 220, 90) if frac > 0.4 else \
                            ((240, 210, 60) if frac > 0.15 else (230, 70, 60))
                        arcade.draw_lrbt_rectangle_filled(x + 4, x + 4 + bw,
                                                          y + 4, y + 8, col)
            border = (255, 215, 120) if i == self.selected \
                else (200, 220, 255, 120)
            arcade.draw_lrbt_rectangle_outline(x, x + hb_w, y, y + hb_h,
                                               border,
                                               3 if i == self.selected else 1)
            arcade.draw_text(str(i + 1), x + 4, y + hb_h - 16,
                             (255, 255, 255, 150), 10, anchor_x="left", bold=True)
        for i in range(HOTBAR_SLOTS + 1):
            gx = start_x + i * (hb_w + 6) - 3
            gy = 16 + hb_h + 10 + math.sin(self.elapsed_time * 3 + i) * 3
            col = [(230, 60, 60), (255, 210, 80), (120, 200, 255),
                   (255, 150, 200), (120, 220, 120)][i % 5]
            arcade.draw_circle_filled(gx, gy, 4, col)
            arcade.draw_circle_filled(gx - 1, gy + 1, 1.5, (255, 255, 255))

    def _draw_slot(self, idx, x, y, size, container="inv"):
        if container == "inv":
            s = self.slots[idx]
        else:
            s = self.chests.get(self.open_chest, [None] * CHEST_SLOTS)[idx]
        arcade.draw_lrbt_rectangle_filled(x, x + size, y, y + size,
                                          (255, 255, 255, 30))
        if s:
            self.draw_item_icon(s[0], x + 12, y + 12, size - 24, idx, 500)
            if s[1] > 1:
                arcade.draw_text(str(s[1]), x + size - 6, y + size - 16,
                                 arcade.color.WHITE, 12, anchor_x="right",
                                 bold=True)
            if s[2]:
                frac = s[2] / TOOL_DUR.get(s[0], 100)
                bw = int((size - 12) * max(0.0, frac))
                arcade.draw_lrbt_rectangle_filled(x + 6, x + size - 6,
                                                  y + 4, y + 7, (40, 40, 40))
                if bw > 0:
                    arcade.draw_lrbt_rectangle_filled(x + 6, x + 6 + bw,
                                                      y + 4, y + 7,
                                                      (90, 220, 90))
        arcade.draw_lrbt_rectangle_outline(x, x + size, y, y + size,
                                           (255, 255, 255, 140), 2)
        if idx < HOTBAR_SLOTS and container == "inv":
            arcade.draw_text(str(idx + 1), x + 4, y + 4,
                             (255, 255, 255, 150), 9, anchor_x="left")
        if container == "inv":
            self.inv_slot_rects.append((x, x + size, y, y + size, idx))
        else:
            self.chest_slot_rects.append((x, x + size, y, y + size, idx))

    def draw_inventory(self):
        has_chest = self.open_chest is not None
        panel_w = 780
        panel_h = 640 if has_chest else 470
        px, py = (SCREEN_WIDTH - panel_w) / 2, (SCREEN_HEIGHT - panel_h) / 2
        arcade.draw_lrbt_rectangle_filled(px, px + panel_w, py, py + panel_h,
                                          (40, 30, 50, 230))
        arcade.draw_lrbt_rectangle_outline(px, px + panel_w, py, py + panel_h,
                                           arcade.color.WHITE, 3)
        title = "Инвентарь и сундук" if has_chest else "Инвентарь"
        title += " — ЛКМ: стак, ПКМ: один предмет"
        arcade.draw_text(title, SCREEN_WIDTH / 2, py + panel_h - 24,
                         arcade.color.WHITE, 15, anchor_x="center", bold=True)

        self.inv_slot_rects = []
        self.chest_slot_rects = []
        slot_w, slot_h, gap = 72, 72, 8
        start_x = px + (panel_w - (9 * slot_w + 8 * gap)) / 2
        top = py + panel_h - 60

        if has_chest:
            cells = self.chests.get(self.open_chest, [None] * CHEST_SLOTS)
            for row in range(3):
                for col in range(9):
                    idx = row * 9 + col
                    x = start_x + col * (slot_w + gap)
                    y = top - row * (slot_h + gap)
                    arcade.draw_lrbt_rectangle_filled(x - 4, x + slot_w + 4,
                                                      y - 4, y + slot_h + 4,
                                                      (120, 85, 45, 160))
                    self._draw_slot(idx, x, y, slot_w, container="chest")
            top -= 3 * (slot_h + gap) + 20

        for row in range(3):
            for col in range(9):
                idx = 9 + row * 9 + col
                x = start_x + col * (slot_w + gap)
                y = top - row * (slot_h + gap)
                self._draw_slot(idx, x, y, slot_w)
        top -= 3 * (slot_h + gap) + 24

        for col in range(9):
            x = start_x + col * (slot_w + gap)
            self._draw_slot(col, x, top, slot_w)

        if self.drag:
            self.draw_item_icon(self.drag[0], self.mouse_x - 20,
                                self.mouse_y - 20, 40, 999, 999)
            if self.drag[1] > 1:
                arcade.draw_text(str(self.drag[1]), self.mouse_x + 12,
                                 self.mouse_y - 26, arcade.color.WHITE, 12,
                                 anchor_x="left", bold=True)

    def draw_craft(self):
        panel_w, panel_h = 860, 620
        px, py = (SCREEN_WIDTH - panel_w) / 2, (SCREEN_HEIGHT - panel_h) / 2
        arcade.draw_lrbt_rectangle_filled(px, px + panel_w, py, py + panel_h,
                                          (30, 40, 35, 235))
        arcade.draw_lrbt_rectangle_outline(px, px + panel_w, py, py + panel_h,
                                           arcade.color.WHITE, 3)
        has_f = self.furnace_near()
        sub = "печь рядом" if has_f else "печь не найдена — плавка недоступна"
        arcade.draw_text(f"Крафт ({sub}) — C закрыть", SCREEN_WIDTH / 2,
                         py + panel_h - 26, arcade.color.WHITE, 17,
                         anchor_x="center", bold=True)

        self.craft_buttons = []
        col_w = panel_w / 2 - 20
        for idx, rec in enumerate(RECIPES):
            col, row = idx // 8, idx % 8
            x = px + 16 + col * (col_w + 8)
            y = py + panel_h - 70 - row * 68

            need_furnace = rec.get("furnace", False)
            can = all(self.count_item(k) >= v for k, v in rec["ing"].items())
            if need_furnace and not has_f:
                can = False
            tool = rec["result"] in TOOLS
            already = tool and self.count_item(rec["result"]) > 0

            arcade.draw_lrbt_rectangle_filled(x, x + col_w, y - 60, y,
                                              (255, 255, 255, 25 if can else 12))
            self.draw_item_icon(rec["result"], x + 6, y - 50, 40, idx, 200)
            if rec["count"] > 1:
                arcade.draw_text(f"×{rec['count']}", x + 50, y - 14,
                                 arcade.color.WHITE, 12, anchor_x="left",
                                 bold=True)
            arcade.draw_text(rec["name"] + (" 🔥" if need_furnace else ""),
                             x + 58, y - 16, arcade.color.WHITE, 13,
                             anchor_x="left", anchor_y="center", bold=True)
            ing_txt = ", ".join(f"{ITEM_NAMES[k]} {self.count_item(k)}/{v}"
                                for k, v in rec["ing"].items())
            arcade.draw_text(ing_txt, x + 58, y - 38,
                             (120, 230, 120) if can else (240, 120, 120),
                             11, anchor_x="left", anchor_y="center")

            if already:
                label, col2 = "Есть", (120, 180, 120)
            elif can:
                label, col2 = "Создать", (90, 190, 90)
            elif need_furnace and not has_f:
                label, col2 = "Печь", (110, 110, 110)
            else:
                label, col2 = "—", (110, 110, 110)
            bx1, bx2 = x + col_w - 92, x + col_w - 8
            by1, by2 = y - 52, y - 24
            if label != "—":
                arcade.draw_lrbt_rectangle_filled(bx1, bx2, by1, by2, col2)
                arcade.draw_text(label, (bx1 + bx2) / 2, (by1 + by2) / 2,
                                 (20, 30, 20), 12, anchor_x="center",
                                 anchor_y="center", bold=True)
            self.craft_buttons.append((bx1, bx2, by1, by2, idx, label == "Создать"))

    def on_draw(self):
        self.clear()

        if self.auth:
            self.auth_draw()
            return
        day = (math.sin(self.day_timer * 0.05) + 1) / 2
        rain = self.weather["level"]
        sky = (int(60 + 80 * day - 30 * rain),
               int(70 + 100 * day - 35 * rain),
               int(110 + 110 * day - 20 * rain))
        arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, SCREEN_HEIGHT, sky)

        self.draw_sky_elements(self.camera.position[0])
        self.camera.use()
        self.draw_clouds()

        cam_x, cam_y = self.camera.position
        if self.shake > 0:
            cam_x += random.uniform(-6, 6) * self.shake
            cam_y += random.uniform(-6, 6) * self.shake
        cam_l, cam_r = cam_x - SCREEN_WIDTH / 2, cam_x + SCREEN_WIDTH / 2
        cam_b, cam_t = cam_y - SCREEN_HEIGHT / 2, cam_y + SCREEN_HEIGHT / 2

        tx1 = max(0, int(cam_l // TILE) - 1)
        tx2 = min(MAP_W - 1, int(cam_r // TILE) + 1)
        ty1 = max(0, int(cam_b // TILE) - 1)
        ty2 = min(MAP_H - 1, int(cam_t // TILE) + 1)
        dayf = (0.45 + 0.55 * day) * (1 - 0.25 * rain)

        for ty in range(ty1, ty2 + 1):
            for tx in range(tx1, tx2 + 1):
                kind = self.world.get(tx, ty)
                if kind == AIR:
                    pass
                elif kind == TNT and any(f["x"] == tx and f["y"] == ty
                                         for f in self.fuse):
                    if int(self.elapsed_time * 8) % 2 == 0:
                        arcade.draw_lrbt_rectangle_filled(tx * TILE,
                                                          tx * TILE + TILE,
                                                          ty * TILE,
                                                          ty * TILE + TILE,
                                                          (255, 255, 255))
                    else:
                        self.draw_block(kind, tx * TILE, ty * TILE, TILE, tx, ty)
                else:
                    self.draw_block(kind, tx * TILE, ty * TILE, TILE, tx, ty)
                l = self.world.light_at(tx, ty, dayf)
                if l < 15:
                    alpha = int(170 * (1 - l / 15))
                    if alpha > 3:
                        arcade.draw_lrbt_rectangle_filled(tx * TILE,
                                                          tx * TILE + TILE,
                                                          ty * TILE,
                                                          ty * TILE + TILE,
                                                          (4, 4, 12, alpha))

        # трещины на ломаемом блоке
        if self.break_target and arcade.MOUSE_BUTTON_LEFT in self.mouse_buttons:
            btx, bty = self.break_target
            kind = self.world.get(btx, bty)
            need = BREAK_TIME.get(kind, 1.0) / PICK_MULT[self.best_pick()]
            frac = min(1.0, self.break_timer / need)
            arcade.draw_lrbt_rectangle_filled(btx * TILE, btx * TILE + TILE * frac,
                                              bty * TILE, bty * TILE + 5,
                                              (255, 255, 255, 200))
            r = random.Random(btx * 77 + bty * 13)
            ncr = int(frac * 6) + 1
            for _ in range(ncr):
                cx = btx * TILE + r.uniform(6, TILE - 6)
                cy = bty * TILE + r.uniform(6, TILE - 6)
                arcade.draw_line(cx, cy, cx + r.uniform(-10, 10),
                                 cy + r.uniform(-10, 10), (20, 20, 20, 180), 2)

        for p in self.particles:
            alpha = int(255 * (p["life"] / p["max"]))
            rgb = color_rgb(p["color"])
            arcade.draw_circle_filled(p["x"], p["y"], p["size"], (*rgb, alpha))

        for e in self.falling:
            arcade.draw_lrbt_rectangle_filled(e["x"] - TILE / 2, e["x"] + TILE / 2,
                                              e["y"] - TILE / 2, e["y"] + TILE / 2,
                                              BLOCK_COLORS[SAND])

        for a in self.arrows:
            ang = math.atan2(a["vy"], a["vx"])
            ex = a["x"] - math.cos(ang) * 16
            ey = a["y"] - math.sin(ang) * 16
            arcade.draw_line(ex, ey, a["x"], a["y"], (150, 110, 70), 2)
            arcade.draw_circle_filled(a["x"], a["y"], 2, (200, 200, 210))

        for m in self.mobs:
            self.draw_mob(m)
        self.draw_steve(self.player)

        tx, ty = self.tile_at_mouse()
        if 0 <= tx < MAP_W and 0 <= ty < MAP_H:
            arcade.draw_lrbt_rectangle_outline(tx * TILE, (tx + 1) * TILE,
                                               ty * TILE, (ty + 1) * TILE,
                                               arcade.color.WHITE, 2)

        self.screen_camera.use()
        self.draw_snow()
        self.draw_lightning()
        self.draw_hud()
        self.draw_hotbar()
        if self.inventory_open or self.open_chest is not None:
            self.draw_inventory()
        if self.craft_open:
            self.draw_craft()

        arcade.draw_text(
            "A/D — идти, W/Space — прыжок, S — вниз, Shift — бег, ЛКМ — атака/ломать, "
            "ПКМ — ставить/сундук, 1–9 — слоты, C — крафт, I — инвентарь, "
            "F — съесть, F5/F9 — сохранить/загрузить",
            SCREEN_WIDTH / 2, 92, (255, 255, 255, 220), 12,
            anchor_x="center", anchor_y="center")

    # ---------- ввод ----------

    def _slot_get(self, container, idx):
        if container == "inv":
            return self.slots[idx]
        return self.chests.get(self.open_chest, [None] * CHEST_SLOTS)[idx]

    def _slot_set(self, container, idx, val):
        if container == "inv":
            self.slots[idx] = val
        else:
            self.chests[self.open_chest][idx] = val

    def _handle_slot_click(self, container, idx, button):
        s = self._slot_get(container, idx)
        if button == arcade.MOUSE_BUTTON_LEFT:
            if self.drag is None:
                if s:
                    self.drag = s
                    self._slot_set(container, idx, None)
            else:
                if s is None:
                    self._slot_set(container, idx, self.drag)
                    self.drag = None
                elif s[0] == self.drag[0] and s[0] not in TOOLS:
                    lim = stack_limit(s[0])
                    take = min(lim - s[1], self.drag[1])
                    s[1] += take
                    rest = self.drag[1] - take
                    self._slot_set(container, idx, s)
                    self.drag = [self.drag[0], rest, self.drag[2]] if rest else None
                else:
                    self._slot_set(container, idx, self.drag)
                    self.drag = s
        elif button == arcade.MOUSE_BUTTON_RIGHT and self.drag:
            if s is None:
                self._slot_set(container, idx, [self.drag[0], 1, self.drag[2]])
                rest = self.drag[1] - 1
            elif (s[0] == self.drag[0] and s[0] not in TOOLS
                  and s[1] < stack_limit(s[0])):
                s[1] += 1
                self._slot_set(container, idx, s)
                rest = self.drag[1] - 1
            else:
                rest = self.drag[1]
            self.drag = [self.drag[0], rest, self.drag[2]] if rest else None

    def on_key_press(self, key, modifiers):

        if self.auth:
            self.auth_key(key)
            return
        self.keys.add(key)
        if key == arcade.key.ESCAPE:
            if self.inventory_open or self.craft_open or self.open_chest is not None:
                if self.drag:
                    self.add_item(*self.drag)
                    self.drag = None
                self.inventory_open = False
                self.craft_open = False
                self.open_chest = None
            else:
                self.window.show_view(NewYearView())
            return
        if key in (arcade.key.I, arcade.key.TAB):
            if self.drag:
                self.add_item(*self.drag)
                self.drag = None
            self.inventory_open = not self.inventory_open
            self.craft_open = False
            if not self.inventory_open:
                self.open_chest = None
            return
        if key == arcade.key.C:
            if self.drag:
                self.add_item(*self.drag)
                self.drag = None
            self.craft_open = not self.craft_open
            self.inventory_open = False
            if not self.craft_open:
                self.open_chest = None
            return
        if key == arcade.key.F:
            for i in range(TOTAL_SLOTS):
                s = self.slots[i]
                if s and s[0] in FOOD:
                    heal, hung = FOOD[s[0]]
                    self.player.hp = min(100, self.player.hp + heal)
                    self.player.hunger = min(20, self.player.hunger + hung)
                    if s[1] > 1:
                        s[1] -= 1
                    else:
                        self.slots[i] = None
                    self.spawn_particles(self.player.x, self.player.y + 20,
                                         (140, 240, 140), 8, 80)
                    break
            return
        if key == arcade.key.F5:
            self.save_game()
            return
        if key == arcade.key.F9:
            self.load_game()
            return
        digit_map = {}
        for name, idx in [("KEY_1", 0), ("KEY_2", 1), ("KEY_3", 2), ("KEY_4", 3),
                          ("KEY_5", 4), ("KEY_6", 5), ("KEY_7", 6), ("KEY_8", 7),
                          ("KEY_9", 8), ("NUM_1", 0), ("NUM_2", 1), ("NUM_3", 2),
                          ("NUM_4", 3), ("NUM_5", 4), ("NUM_6", 5), ("NUM_7", 6),
                          ("NUM_8", 7), ("NUM_9", 8)]:
            code = getattr(arcade.key, name, None)
            if code is not None:
                digit_map[code] = idx
        if key in digit_map:
            self.selected = digit_map[key]
        if key == arcade.key.Q:
            self.selected = (self.selected - 1) % HOTBAR_SLOTS
        elif key == arcade.key.E:
            self.selected = (self.selected + 1) % HOTBAR_SLOTS

    def on_key_release(self, key, modifiers):
        self.keys.discard(key)

    def on_mouse_motion(self, x, y, dx, dy):
        self.mouse_x, self.mouse_y = x, y

    def on_text(self, text):
        if self.auth:
            self.auth_text(text)

    def on_mouse_press(self, x, y, button, modifiers):
        self.mouse_x, self.mouse_y = x, y

        if self.auth:
            self.auth_click(x, y)
            return
        self.mouse_buttons.add(button)

        if self.inventory_open or self.open_chest is not None:
            if self.open_chest is not None:
                for (rx1, rx2, ry1, ry2, idx) in self.chest_slot_rects:
                    if rx1 <= x <= rx2 and ry1 <= y <= ry2:
                        self._handle_slot_click("chest", idx, button)
                        return
            for (rx1, rx2, ry1, ry2, idx) in self.inv_slot_rects:
                if rx1 <= x <= rx2 and ry1 <= y <= ry2:
                    self._handle_slot_click("inv", idx, button)
                    return
            return

        if self.craft_open:
            if button == arcade.MOUSE_BUTTON_LEFT:
                for (bx1, bx2, by1, by2, idx, active) in self.craft_buttons:
                    if active and bx1 <= x <= bx2 and by1 <= y <= by2:
                        self.do_craft(idx)
                        return
            return

        if button == arcade.MOUSE_BUTTON_RIGHT:
            tx, ty = self.tile_at_mouse()
            if self.world.get(tx, ty) == CHEST and (tx, ty) in self.chests:
                self.open_chest = (tx, ty)
                self.inventory_open = True
                self.craft_open = False
                return
            s = self.slots[self.selected]
            if s and s[0] in ALL_BLOCKS and s[0] not in (LAVA, WATER):
                if 0 <= tx < MAP_W and 0 <= ty < MAP_H:
                    if self.world.get(tx, ty) == AIR \
                            and not self.player_overlaps(tx, ty):
                        if s[1] > 1:
                            s[1] -= 1
                        else:
                            self.slots[self.selected] = None
                        self.world.set(tx, ty, s[0])
                        if s[0] == CHEST:
                            self.chests[(tx, ty)] = [None] * CHEST_SLOTS
                        self.world.recompute_light()

    def on_mouse_release(self, x, y, button, modifiers):
        self.mouse_buttons.discard(button)

    def on_mouse_scroll(self, x, y, scroll_x, scroll_y):
        if not (self.inventory_open or self.craft_open):
            self.selected = (self.selected - int(scroll_y)) % HOTBAR_SLOTS


def hash_password(login, pwd):
    return hashlib.sha256(f"mc2d:{login}:{pwd}".encode("utf-8")).hexdigest()


def load_accounts():
    if not os.path.exists(AUTH_PATH):
        return {}
    try:
        with open(AUTH_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_accounts(accounts):
    try:
        with open(AUTH_PATH, "w", encoding="utf-8") as f:
            json.dump(accounts, f, ensure_ascii=False, indent=2)
    except OSError:
        pass


def auth():
    accounts = load_accounts()
    print("=" * 44)
    print("   Minecraft 2D Deluxe — вход в игру")
    print("=" * 44)
    while True:
        print("\n1 — войти, 2 — регистрация, 0 — выход")
        choice = input("> ").strip()
        if choice == "0":
            return None
        if choice not in ("1", "2"):
            print("Введите 1, 2 или 0.")
            continue
        login = input("Логин: ").strip()
        if not login or any(ch in login for ch in '/\\:*?"<>| .'):
            print("Некорректный логин (без слэшей, пробелов и точек).")
            continue
        if choice == "2":
            if login in accounts:
                print("Такой логин уже занят.")
                continue
            pwd = input("Пароль: ")
            pwd2 = input("Повторите пароль: ")
            if not pwd or pwd != pwd2:
                print("Пароли пустые или не совпадают.")
                continue
            accounts[login] = hash_password(login, pwd)
            save_accounts(accounts)
            print(f"Аккаунт «{login}» создан! Загружаю игру…")
            return login
        # вход
        if login not in accounts:
            print("Логин не найден. Зарегистрируйтесь — пункт 2.")
            continue
        pwd = input("Пароль: ")
        if accounts[login] == hash_password(login, pwd):
            print(f"Добро пожаловать, {login}! Загружаю последний мир…")
            return login
        print("Неверный пароль.")


def find_spawn(world):
    center = MAP_W // 2
    for offset in range(MAP_W // 2):
        for tx in ([center] if offset == 0 else [center - offset,
                                                 center + offset]):
            if not (2 <= tx < MAP_W - 2):
                continue
            top = 0
            for ty in range(MAP_H - 1, -1, -1):
                if world.is_solid(tx, ty):
                    top = ty
                    break
            if top == 0:
                continue
            if world.get(tx, top) in (WOOD, LEAVES, WATER, LAVA, CHEST):
                continue
            if all(world.get(tx, ty) == AIR
                   for ty in range(top + 1, min(top + 4, MAP_H))):
                return tx, top
    best_x, best_top = MAP_W // 2, 0
    for tx in range(2, MAP_W - 2):
        for ty in range(MAP_H - 1, -1, -1):
            if world.is_solid(tx, ty):
                if ty > best_top:
                    best_top, best_x = ty, tx
                break
    return best_x, best_top


def player_in_solid_pos(world, x, y, w=28, h=48):
    x1, x2 = int((x - w / 2) // TILE), int((x + w / 2) // TILE)
    y1, y2 = int((y - h / 2) // TILE), int((y + h / 2) // TILE)
    for ty in range(y1, y2 + 1):
        for tx in range(x1, x2 + 1):
            if world.is_solid(tx, ty):
                return True
    return False


BEST_PATH = "candy_best.txt"


class Candy:
    def __init__(self):
        self.reset()
        self.y = random.uniform(SCREEN_HEIGHT, SCREEN_HEIGHT + 400)

    def reset(self):
        self.x = random.uniform(60, SCREEN_WIDTH - 60)
        self.y = SCREEN_HEIGHT + 40
        self.kind = random.choice(["candy", "lollipop", "cupcake", "donut", "icecream"])
        self.color = random.choice([
            (255, 120, 160), (255, 180, 80), (120, 200, 255),
            (200, 140, 255), (140, 255, 180), (255, 220, 120),
        ])
        self.size = random.uniform(20, 30)
        self.speed = random.uniform(140, 260)
        self.rot = random.uniform(0, math.tau)
        self.rot_speed = random.uniform(-3, 3)
        self.phase = random.uniform(0, math.tau)

    def update(self, dt, speed_mult):
        self.y -= self.speed * speed_mult * dt
        self.rot += self.rot_speed * dt
        self.phase += dt * 4
        self.x += math.sin(self.phase) * 30 * dt
        if self.y < -40:
            self.reset()

    def draw(self):
        x, y, s = self.x, self.y, self.size
        if self.kind == "candy":
            arcade.draw_ellipse_filled(x, y, s * 1.4, s, self.color, math.degrees(self.rot))
            arcade.draw_circle_filled(x - s * 0.7, y, s * 0.35, self.color)
            arcade.draw_circle_filled(x + s * 0.7, y, s * 0.35, self.color)
            arcade.draw_circle_filled(x - s * 0.2, y + s * 0.15, s * 0.15, (255, 255, 255, 180))
        elif self.kind == "lollipop":
            arcade.draw_circle_filled(x, y, s * 0.9, self.color)
            for i in range(3):
                a = self.rot + i * math.tau / 3
                arcade.draw_arc_outline(x, y, s * 1.6, s * 1.6,
                                        (255, 255, 255, 200),
                                        math.degrees(a), math.degrees(a) + 60, 3)
            arcade.draw_line(x, y - s * 0.9, x, y - s * 1.6, (240, 220, 180), 4)
        elif self.kind == "cupcake":
            arcade.draw_polygon_filled([
                (x - s * 0.7, y - s * 0.6),
                (x + s * 0.7, y - s * 0.6),
                (x + s * 0.5, y - s * 1.1),
                (x - s * 0.5, y - s * 1.1),
            ], (200, 150, 100))
            arcade.draw_circle_filled(x - s * 0.4, y - s * 0.2, s * 0.5, self.color)
            arcade.draw_circle_filled(x + s * 0.4, y - s * 0.2, s * 0.5, self.color)
            arcade.draw_circle_filled(x, y + s * 0.1, s * 0.55, self.color)
            arcade.draw_circle_filled(x, y + s * 0.5, s * 0.2, (255, 80, 120))
        elif self.kind == "donut":
            arcade.draw_circle_filled(x, y, s, (220, 170, 100))
            arcade.draw_circle_filled(x, y, s * 0.45, (240, 210, 170))
            for i in range(6):
                a = self.rot + i * math.tau / 6
                arcade.draw_circle_filled(
                    x + math.cos(a) * s * 0.7, y + math.sin(a) * s * 0.7,
                    s * 0.12, self.color
                )
        elif self.kind == "icecream":
            arcade.draw_polygon_filled([
                (x - s * 0.5, y),
                (x + s * 0.5, y),
                (x, y - s * 1.3),
            ], (230, 190, 130))
            arcade.draw_circle_filled(x, y + s * 0.3, s * 0.6, self.color)
            arcade.draw_circle_filled(x, y + s * 0.9, s * 0.45, (255, 200, 220))
            arcade.draw_circle_filled(x, y + s * 1.3, s * 0.18, (255, 80, 120))


class Bomb:
    def __init__(self):
        self.reset()
        self.y = random.uniform(SCREEN_HEIGHT, SCREEN_HEIGHT + 400)

    def reset(self):
        self.x = random.uniform(60, SCREEN_WIDTH - 60)
        self.y = SCREEN_HEIGHT + 40
        self.size = random.uniform(22, 30)
        self.speed = random.uniform(160, 260)
        self.phase = random.uniform(0, math.tau)

    def update(self, dt, speed_mult):
        self.y -= self.speed * speed_mult * dt
        self.phase += dt * 5
        if self.y < -40:
            self.reset()

    def draw(self):
        x, y, s = self.x, self.y, self.size
        arcade.draw_circle_filled(x, y, s, (40, 40, 60))
        arcade.draw_circle_filled(x - s * 0.3, y + s * 0.3, s * 0.25, (120, 120, 150))
        arcade.draw_line(x, y + s, x + s * 0.3, y + s * 1.4, (120, 80, 40), 3)
        p = 0.5 + 0.5 * math.sin(self.phase)
        arcade.draw_circle_filled(x + s * 0.3, y + s * 1.4, s * 0.25 * (0.5 + p), (255, 180, 60))
        arcade.draw_circle_filled(x + s * 0.3, y + s * 1.4, s * 0.12 * (0.5 + p), (255, 240, 160))


class Bonus:
    def __init__(self):
        self.reset()
        self.y = random.uniform(SCREEN_HEIGHT, SCREEN_HEIGHT + 400)

    def reset(self):
        self.x = random.uniform(60, SCREEN_WIDTH - 60)
        self.y = SCREEN_HEIGHT + 40
        self.kind = random.choice(["heart", "star", "rainbow"])
        self.size = random.uniform(18, 26)
        self.speed = random.uniform(120, 200)
        self.phase = random.uniform(0, math.tau)

    def update(self, dt, speed_mult):
        self.y -= self.speed * speed_mult * dt
        self.phase += dt * 3
        if self.y < -40:
            self.reset()

    def draw(self):
        x, y, s = self.x, self.y, self.size
        if self.kind == "heart":
            c = (255, 80, 120)
            arcade.draw_circle_filled(x - s * 0.5, y + s * 0.3, s * 0.6, c)
            arcade.draw_circle_filled(x + s * 0.5, y + s * 0.3, s * 0.6, c)
            arcade.draw_triangle_filled(
                x - s * 1.05, y + s * 0.1,
                x + s * 1.05, y + s * 0.1,
                x, y - s * 1.1, c
            )
            arcade.draw_circle_filled(x - s * 0.3, y + s * 0.5, s * 0.2, (255, 255, 255, 200))
        elif self.kind == "star":
            pts = []
            for i in range(10):
                a = self.phase + i * math.pi / 5
                r = s if i % 2 == 0 else s * 0.45
                pts.append((x + math.cos(a) * r, y + math.sin(a) * r))
            arcade.draw_polygon_filled(pts, (255, 220, 80))
            arcade.draw_circle_filled(x, y, s * 0.25, (255, 255, 200))
        elif self.kind == "rainbow":
            for i, c in enumerate([(255, 80, 100), (255, 160, 80), (255, 230, 80),
                                   (120, 220, 120), (120, 180, 255), (180, 120, 255)]):
                arcade.draw_arc_outline(x, y, s * 2.4 - i * s * 0.3, s * 1.4 - i * s * 0.2,
                                        c, 0, 180, 4)


class Particle2:
    def __init__(self, x, y, color):
        ang = random.uniform(0, math.tau)
        sp = random.uniform(80, 240)
        self.x = x
        self.y = y
        self.vx = math.cos(ang) * sp
        self.vy = math.sin(ang) * sp
        self.life = random.uniform(0.4, 0.9)
        self.max_life = self.life
        self.size = random.uniform(3, 7)
        self.color = color

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy -= 300 * dt
        self.life -= dt

    def draw(self):
        if self.life <= 0:
            return
        k = self.life / self.max_life
        arcade.draw_circle_filled(self.x, self.y, self.size * k, (*self.color, int(255 * k)))


class CatGirl:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.t = 0.0
        self.blink_t = 0.0
        self.blink = 1.0
        self.basket_x = x

    def update(self, dt):
        self.t += dt
        self.blink_t += dt
        if self.blink_t > 3.0:
            self.blink_t = 0
            self.blink = 0.1
        else:
            self.blink = min(1.0, self.blink + dt * 8)

    def draw(self):
        x = self.basket_x
        y = self.y + math.sin(self.t * 2) * 4

        # тень
        arcade.draw_ellipse_filled(x, self.y - 90, 100, 20, (0, 0, 0, 50))

        # платьице
        arcade.draw_triangle_filled(x - 45, y - 70, x + 45, y - 70, x, y + 30, (255, 120, 180))
        arcade.draw_circle_filled(x - 30, y - 60, 12, (255, 120, 180))
        arcade.draw_circle_filled(x + 30, y - 60, 12, (255, 120, 180))
        # бантик
        arcade.draw_circle_filled(x - 12, y - 20, 8, (255, 255, 255))
        arcade.draw_circle_filled(x + 12, y - 20, 8, (255, 255, 255))
        arcade.draw_circle_filled(x, y - 20, 5, (255, 80, 120))

        # голова
        arcade.draw_circle_filled(x, y + 60, 40, (255, 220, 190))
        # ушки
        arcade.draw_triangle_filled(x - 32, y + 85, x - 12, y + 85, x - 22, y + 125, (255, 220, 190))
        arcade.draw_triangle_filled(x + 32, y + 85, x + 12, y + 85, x + 22, y + 125, (255, 220, 190))
        arcade.draw_triangle_filled(x - 26, y + 90, x - 16, y + 90, x - 22, y + 115, (255, 180, 180))
        arcade.draw_triangle_filled(x + 26, y + 90, x + 16, y + 90, x + 22, y + 115, (255, 180, 180))

        # волосы
        arcade.draw_arc_outline(x, y + 60, 80, 80, (140, 90, 60), 0, 180, 12)

        # глаза
        eye_h = max(3, 14 * self.blink)
        arcade.draw_ellipse_filled(x - 14, y + 60, 12, eye_h, (40, 25, 30))
        arcade.draw_ellipse_filled(x + 14, y + 60, 12, eye_h, (40, 25, 30))
        if self.blink > 0.5:
            arcade.draw_circle_filled(x - 16, y + 63, 3, (255, 255, 255))
            arcade.draw_circle_filled(x + 12, y + 63, 3, (255, 255, 255))
            arcade.draw_circle_filled(x - 17, y + 68, 2, (255, 255, 255))
            arcade.draw_circle_filled(x + 11, y + 68, 2, (255, 255, 255))

        # румянец
        arcade.draw_circle_filled(x - 28, y + 48, 8, (255, 160, 170, 180))
        arcade.draw_circle_filled(x + 28, y + 48, 8, (255, 160, 170, 180))

        # носик и ротик
        arcade.draw_circle_filled(x, y + 50, 3, (255, 140, 140))
        arcade.draw_arc_outline(x, y + 42, 14, 8, (200, 100, 110), 200, 340, 2)

        # корзинка
        bx = x
        arcade.draw_polygon_filled([
            (bx - 55, y - 50),
            (bx + 55, y - 50),
            (bx + 40, y - 100),
            (bx - 40, y - 100),
        ], (200, 150, 90))
        for i in range(5):
            arcade.draw_line(bx - 55 + i * 22, y - 50, bx - 40 + i * 16, y - 100, (150, 100, 50), 2)
        arcade.draw_arc_outline(bx, y - 50, 110, 60, (150, 100, 50), 0, 180, 6)


class CandyGame(arcade.View):
    def __init__(self):
        super().__init__()
        self.t = 0.0
        self.candies = [Candy() for _ in range(8)]
        self.bombs = [Bomb() for _ in range(3)]
        self.bonuses = [Bonus() for _ in range(2)]
        self.particles = []
        self.girl = CatGirl(SCREEN_WIDTH // 2, 230)
        self.score = 0
        self.lives = 3
        self.best = self._load_best()
        self.game_over = False
        self.star_timer = 0.0
        self.star_mult = 1
        self.flash = 0.0
        self.message = ""
        self.message_t = 0.0
        self.keys = set()
        self.clouds = [
            {"x": random.uniform(0, SCREEN_WIDTH),
             "y": random.uniform(SCREEN_HEIGHT - 200, SCREEN_HEIGHT - 60),
             "w": random.uniform(120, 260), "v": random.uniform(5, 15)}
            for _ in range(8)
        ]
        self.spawn_timer = 0.0

    def reset_game(self):
        self.t = 0.0
        self.candies = [Candy() for _ in range(8)]
        self.bombs = [Bomb() for _ in range(3)]
        self.bonuses = [Bonus() for _ in range(2)]
        self.particles = []
        self.girl.basket_x = SCREEN_WIDTH // 2
        self.score = 0
        self.lives = 3
        self.game_over = False
        self.star_timer = 0.0
        self.star_mult = 1
        self.flash = 0.0
        self.message = ""
        self.message_t = 0.0

    def _load_best(self):
        if os.path.exists(BEST_PATH):
            try:
                with open(BEST_PATH, "r") as f:
                    return int(f.read().strip() or 0)
            except (OSError, ValueError):
                return 0
        return 0

    def _save_best(self):
        try:
            with open(BEST_PATH, "w") as f:
                f.write(str(self.best))
        except OSError:
            pass

    def on_update(self, dt):
        self.t += dt
        self.flash = max(0.0, self.flash - dt * 4)
        if self.message_t > 0:
            self.message_t -= dt
        if self.game_over:
            return

        speed_mult = 1.0 + min(1.0, self.t * 0.02)

        if arcade.key.LEFT in self.keys or arcade.key.A in self.keys:
            self.girl.basket_x -= 500 * dt
        if arcade.key.RIGHT in self.keys or arcade.key.D in self.keys:
            self.girl.basket_x += 500 * dt
        self.girl.basket_x = max(80, min(SCREEN_WIDTH - 80, self.girl.basket_x))
        self.girl.update(dt)

        for c in self.candies:
            c.update(dt, speed_mult)
        for b in self.bombs:
            b.update(dt, speed_mult)
        for bn in self.bonuses:
            bn.update(dt, speed_mult)

        for p in self.particles:
            p.update(dt)
        self.particles = [p for p in self.particles if p.life > 0]

        for cl in self.clouds:
            cl["x"] += cl["v"] * dt
            if cl["x"] > SCREEN_WIDTH + 150:
                cl["x"] = -150

        bx = self.girl.basket_x
        by = self.girl.y - 70

        for c in list(self.candies):
            if abs(c.x - bx) < 60 and abs(c.y - by) < 40:
                self.score += 10 * self.star_mult
                self.flash = 0.5
                for _ in range(10):
                    self.particles.append(Particle2(c.x, c.y, c.color))
                c.reset()
                c.y = SCREEN_HEIGHT + random.uniform(0, 200)
                self.message = random.choice(["Вкусно!", "Ммм!", "Сладко!", "Ещё!", "Ням!"])
                self.message_t = 0.8

        for b in list(self.bombs):
            if abs(b.x - bx) < 60 and abs(b.y - by) < 40:
                self.lives -= 1
                self.flash = 1.0
                self.message = "Ой-ой!"
                self.message_t = 1.2
                for _ in range(15):
                    self.particles.append(Particle2(b.x, b.y, (120, 120, 150)))
                b.reset()
                b.y = SCREEN_HEIGHT + random.uniform(0, 300)
                if self.lives <= 0:
                    self.game_over = True
                    if self.score > self.best:
                        self.best = self.score
                        self._save_best()
                break

        for bn in list(self.bonuses):
            if abs(bn.x - bx) < 60 and abs(bn.y - by) < 40:
                if bn.kind == "heart":
                    self.lives = min(5, self.lives + 1)
                    self.message = "+1 жизнь!"
                elif bn.kind == "star":
                    self.star_timer = 5.0
                    self.star_mult = 2
                    self.message = "×2 очки!"
                elif bn.kind == "rainbow":
                    self.score += 50
                    self.message = "+50!"
                self.message_t = 1.2
                self.flash = 0.7
                for _ in range(15):
                    self.particles.append(Particle2(bn.x, bn.y, (255, 220, 120)))
                bn.reset()
                bn.y = SCREEN_HEIGHT + random.uniform(0, 300)

        if self.star_timer > 0:
            self.star_timer -= dt
            if self.star_timer <= 0:
                self.star_mult = 1

        self.spawn_timer += dt
        if self.spawn_timer >= 3.0 and len(self.candies) < 14:
            self.spawn_timer = 0
            self.candies.append(Candy())
        if len(self.bombs) < 3 + int(self.t // 30):
            self.bombs.append(Bomb())
        if len(self.bonuses) < 2:
            self.bonuses.append(Bonus())

    def on_draw(self):
        self.clear()

        for i in range(30):
            t = i / 30
            r = int(255 - 20 * t)
            g = int(200 + 20 * t)
            b = int(230 + 20 * t)
            arcade.draw_lbwh_rectangle_filled(
                0, i * SCREEN_HEIGHT / 30,
                SCREEN_WIDTH, SCREEN_HEIGHT / 30 + 1,
                (r, g, b)
            )

        for cl in self.clouds:
            arcade.draw_ellipse_filled(cl["x"], cl["y"], cl["w"], cl["w"] * 0.35, (255, 255, 255, 180))
            arcade.draw_ellipse_filled(cl["x"] - cl["w"] * 0.25, cl["y"] - 10,
                                       cl["w"] * 0.6, cl["w"] * 0.25, (255, 255, 255, 180))
            arcade.draw_ellipse_filled(cl["x"] + cl["w"] * 0.3, cl["y"] - 8,
                                       cl["w"] * 0.5, cl["w"] * 0.2, (255, 255, 255, 180))

        arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, 80, (140, 220, 140))
        for i in range(0, SCREEN_WIDTH, 20):
            arcade.draw_line(i, 80, i + 5, 95, (100, 180, 100), 2)

        for c in self.candies:
            c.draw()
        for b in self.bombs:
            b.draw()
        for bn in self.bonuses:
            bn.draw()
        for p in self.particles:
            p.draw()

        self.girl.draw()

        arcade.draw_text(f"Очки: {self.score}", 20, SCREEN_HEIGHT - 40,
                         (120, 60, 90), 24, font_name="Arial", bold=True)
        arcade.draw_text(f"Рекорд: {self.best}", 20, SCREEN_HEIGHT - 72,
                         (120, 60, 90, 200), 16, font_name="Arial")
        for i in range(self.lives):
            hx = SCREEN_WIDTH - 40 - i * 36
            hy = SCREEN_HEIGHT - 40
            arcade.draw_circle_filled(hx - 7, hy + 5, 9, (255, 80, 120))
            arcade.draw_circle_filled(hx + 7, hy + 5, 9, (255, 80, 120))
            arcade.draw_triangle_filled(hx - 16, hy + 2, hx + 16, hy + 2, hx, hy - 18, (255, 80, 120))

        if self.star_timer > 0:
            arcade.draw_text(f"×2: {self.star_timer:.1f}с", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 40,
                             (255, 180, 60), 20, anchor_x="center",
                             font_name="Arial", bold=True)

        if self.message_t > 0:
            a = int(255 * min(1.0, self.message_t))
            arcade.draw_text(self.message, SCREEN_WIDTH // 2, 120,
                             (255, 80, 140, a), 30,
                             anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)

        if self.flash > 0:
            arcade.draw_lrbt_rectangle_filled(
                0, SCREEN_WIDTH, 0, SCREEN_HEIGHT,
                (255, 255, 255, int(80 * self.flash))
            )

        if self.game_over:
            arcade.draw_lrbt_rectangle_filled(
                0, SCREEN_WIDTH, 0, SCREEN_HEIGHT, (0, 0, 0, 160)
            )
            arcade.draw_text("Игра окончена", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60,
                             (255, 240, 250), 48, anchor_x="center", anchor_y="center",
                             font_name="Arial", bold=True)
            arcade.draw_text(f"Твой результат: {self.score}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2,
                             (255, 240, 250), 26, anchor_x="center", anchor_y="center")
            arcade.draw_text(f"Рекорд: {self.best}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40,
                             (255, 220, 240), 22, anchor_x="center", anchor_y="center")
            arcade.draw_text("Нажми R, чтобы сыграть снова", SCREEN_WIDTH // 2,
                             SCREEN_HEIGHT // 2 - 100,
                             (255, 240, 250, 220), 18, anchor_x="center", anchor_y="center")

    def on_mouse_motion(self, x, y, dx, dy):
        if not self.game_over:
            self.girl.basket_x = max(80, min(SCREEN_WIDTH - 80, x))

    def on_key_press(self, key, modifiers):
        self.keys.add(key)
        if key == arcade.key.ESCAPE:
            self.window.show_view(NewYearView())
        elif key == arcade.key.R and self.game_over:
            self.reset_game()

    def on_key_release(self, key, modifiers):
        self.keys.discard(key)


class CatGame(arcade.View):
    def __init__(self):
        super().__init__()
        arcade.set_background_color((20, 30, 60))
        self.t = 0.0
        self.snowflakes = [
            {"x": random.uniform(0, SCREEN_WIDTH),
             "y": random.uniform(0, SCREEN_HEIGHT),
             "size": random.uniform(2, 5),
             "speed": random.uniform(40, 100),
             "drift": random.uniform(-15, 15),
             "phase": random.uniform(0, math.tau)}
            for _ in range(140)
        ]
        self.garland = [
            {"x": 200 + i * 36,
             "y": 660 - math.sin(i / 25 * math.pi) * 40,
             "color": random.choice([
                 (255, 80, 100), (255, 200, 80), (120, 220, 255),
                 (200, 140, 255), (140, 255, 180)
             ]),
             "phase": random.uniform(0, math.tau)}
            for i in range(26)
        ]

    def on_update(self, dt):
        self.t += dt
        for f in self.snowflakes:
            f["y"] -= f["speed"] * dt
            f["phase"] += dt * 2
            f["x"] += (f["drift"] + math.sin(f["phase"]) * 12) * dt
            if f["y"] < -10:
                f["y"] = SCREEN_HEIGHT + 10
                f["x"] = random.uniform(0, SCREEN_WIDTH)
        for g in self.garland:
            g["phase"] += dt * 3

    def on_draw(self):
        self.clear()

        # ночное небо — градиент
        for i in range(30):
            t = i / 30
            r = int(15 + 25 * t)
            g = int(25 + 40 * t)
            b = int(55 + 80 * t)
            arcade.draw_lbwh_rectangle_filled(
                0, i * SCREEN_HEIGHT / 30,
                SCREEN_WIDTH, SCREEN_HEIGHT / 30 + 1,
                (r, g, b)
            )

        # ёлки
        for (base_x, base_y, h) in ((120, 180, 300), (220, 180, 220),
                                    (1060, 180, 280), (1160, 180, 200)):
            arcade.draw_lrbt_rectangle_filled(base_x - 10, base_x + 10,
                                              base_y - 20, base_y, (100, 60, 30))
            for i in range(3):
                ty = base_y + i * h / 4
                half_w = 90 - i * 20
                arcade.draw_triangle_filled(
                    base_x - half_w, ty,
                    base_x + half_w, ty,
                    base_x, ty + h / 4 + 40,
                    (30, 100, 60)
                )

        # снег на земле
        arcade.draw_lrbt_rectangle_filled(0, SCREEN_WIDTH, 0, 60, (240, 250, 255))

        # подарки
        for (x, y, w, h, col) in ((360, 40, 60, 60, (220, 60, 70)),
                                  (420, 40, 45, 45, (60, 160, 220)),
                                  (880, 40, 70, 70, (140, 200, 90)),
                                  (940, 40, 50, 50, (200, 120, 220))):
            arcade.draw_lrbt_rectangle_filled(x - w / 2, x + w / 2, y, y + h, col)
            arcade.draw_lrbt_rectangle_filled(x - w / 2, x + w / 2, y + h - 6, y + h, (255, 255, 255))
            arcade.draw_lrbt_rectangle_filled(x - 4, x + 4, y, y + h, (255, 230, 140))
            arcade.draw_circle_filled(x - 8, y + h + 6, 8, (255, 230, 140))
            arcade.draw_circle_filled(x + 8, y + h + 6, 8, (255, 230, 140))

        # гирлянда
        pts = [(g["x"], g["y"]) for g in self.garland]
        for i in range(len(pts) - 1):
            arcade.draw_line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
                             (60, 60, 70), 2)
        for g in self.garland:
            arcade.draw_circle_filled(g["x"], g["y"], 8, g["color"])

        # снежинки
        for f in self.snowflakes:
            arcade.draw_circle_filled(f["x"], f["y"], f["size"], (255, 255, 255, 220))

        # --- КОТ (без изменений) ---
        arcade.draw_line(500, 300, 800, 300, arcade.color.BLACK, 15)
        arcade.draw_line(500, 300, 500, 400, arcade.color.BLACK, 15)
        arcade.draw_line(800, 300, 800, 400, arcade.color.BLACK, 15)
        arcade.draw_line(500, 500, 550, 550, arcade.color.BLACK, 15)
        arcade.draw_line(550, 550, 600, 500, arcade.color.BLACK, 15)
        arcade.draw_line(600, 500, 700, 500, arcade.color.BLACK, 15)
        arcade.draw_line(700, 500, 750, 550, arcade.color.BLACK, 15)
        arcade.draw_line(750, 550, 800, 500, arcade.color.BLACK, 15)
        arcade.draw_line(825, 475, 900, 525, arcade.color.BLACK, 15)
        arcade.draw_line(825, 450, 900, 425, arcade.color.BLACK, 15)
        arcade.draw_line(475, 475, 400, 525, arcade.color.BLACK, 15)
        arcade.draw_line(475, 450, 400, 425, arcade.color.BLACK, 15)
        arcade.draw_line(550, 450, 600, 400, arcade.color.BLACK, 15)
        arcade.draw_line(600, 450, 550, 400, arcade.color.BLACK, 15)
        arcade.draw_ellipse_outline(700, 425, 110, 80, arcade.color.BLACK, 15, tilt_angle=20)

        arcade.draw_text("С Новым годом!", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50,
                         (255, 230, 160), 30, anchor_x="center",
                         font_name="Arial", bold=True)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(NewYearView())


def main():
    MyWindow()
    arcade.run()


if __name__ == "__main__":
    main()
