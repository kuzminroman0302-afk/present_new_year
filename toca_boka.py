import json
import math
import os
import random

import arcade

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_TITLE = "Укрась комнату — 5 комнат"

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


class RoomGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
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
            arcade.draw_lrbt_rectangle_filled(cx - 110*s, cx + 110*s, cy - 35*s, cy + 20*s, (200, 60, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 110*s, cx + 110*s, cy - 55*s, cy - 35*s, (160, 40, 40))
            arcade.draw_lrbt_rectangle_filled(cx - 110*s, cx - 90*s, cy - 35*s, cy + 35*s, (160, 40, 40))
            arcade.draw_lrbt_rectangle_filled(cx + 90*s, cx + 110*s, cy - 35*s, cy + 35*s, (160, 40, 40))
            arcade.draw_lrbt_rectangle_filled(cx - 90*s, cx - 35*s, cy - 35*s, cy + 10*s, (230, 90, 90))
            arcade.draw_lrbt_rectangle_filled(cx - 35*s, cx + 35*s, cy - 35*s, cy + 10*s, (230, 90, 90))
            arcade.draw_lrbt_rectangle_filled(cx + 35*s, cx + 90*s, cy - 35*s, cy + 10*s, (230, 90, 90))
        elif kind == ARMCHAIR:
            arcade.draw_lrbt_rectangle_filled(cx - 55*s, cx + 55*s, cy - 40*s, cy + 20*s, (60, 90, 160))
            arcade.draw_lrbt_rectangle_filled(cx - 55*s, cx - 35*s, cy - 40*s, cy + 40*s, (40, 70, 140))
            arcade.draw_lrbt_rectangle_filled(cx + 35*s, cx + 55*s, cy - 40*s, cy + 40*s, (40, 70, 140))
            arcade.draw_lrbt_rectangle_filled(cx - 35*s, cx + 35*s, cy - 40*s, cy + 10*s, (80, 110, 180))
        elif kind == TABLE:
            arcade.draw_lrbt_rectangle_filled(cx - 70*s, cx + 70*s, cy + 15*s, cy + 35*s, (140, 90, 50))
            arcade.draw_lrbt_rectangle_filled(cx - 60*s, cx - 50*s, cy - 30*s, cy + 15*s, (110, 70, 40))
            arcade.draw_lrbt_rectangle_filled(cx + 50*s, cx + 60*s, cy - 30*s, cy + 15*s, (110, 70, 40))
        elif kind == CHAIR:
            arcade.draw_lrbt_rectangle_filled(cx - 30*s, cx + 30*s, cy + 20*s, cy + 55*s, (150, 100, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 30*s, cx + 30*s, cy - 10*s, cy + 25*s, (180, 120, 70))
            arcade.draw_lrbt_rectangle_filled(cx - 25*s, cx - 20*s, cy - 55*s, cy - 5*s, (100, 60, 30))
            arcade.draw_lrbt_rectangle_filled(cx + 20*s, cx + 25*s, cy - 55*s, cy - 5*s, (100, 60, 30))
        elif kind == BED:
            arcade.draw_lrbt_rectangle_filled(cx - 120*s, cx + 120*s, cy - 30*s, cy + 30*s, (220, 220, 240))
            arcade.draw_lrbt_rectangle_filled(cx - 120*s, cx + 120*s, cy - 50*s, cy - 30*s, (150, 100, 70))
            arcade.draw_lrbt_rectangle_filled(cx - 120*s, cx - 100*s, cy - 30*s, cy + 55*s, (150, 100, 70))
            arcade.draw_circle_filled(cx - 80*s, cy + 15*s, 22*s, (255, 255, 255))
            arcade.draw_lrbt_rectangle_filled(cx - 30*s, cx + 120*s, cy - 25*s, cy + 25*s, (240, 130, 150))
        elif kind == WARDROBE:
            arcade.draw_lrbt_rectangle_filled(cx - 60*s, cx + 60*s, cy - 100*s, cy + 100*s, (150, 100, 60))
            arcade.draw_lrbt_rectangle_outline(cx - 60*s, cx + 60*s, cy - 100*s, cy + 100*s, (100, 60, 30), 3)
            arcade.draw_line(cx, cy - 100*s, cx, cy + 100*s, (100, 60, 30), 3)
            arcade.draw_circle_filled(cx - 8*s, cy, 4*s, (255, 220, 100))
            arcade.draw_circle_filled(cx + 8*s, cy, 4*s, (255, 220, 100))
        elif kind == BOOKSHELF:
            arcade.draw_lrbt_rectangle_filled(cx - 70*s, cx + 70*s, cy - 100*s, cy + 100*s, (140, 90, 50))
            arcade.draw_lrbt_rectangle_outline(cx - 70*s, cx + 70*s, cy - 100*s, cy + 100*s, (90, 55, 30), 3)
            for shelf_y in (-70, -20, 30, 80):
                arcade.draw_lrbt_rectangle_filled(cx - 65*s, cx + 65*s, cy + shelf_y*s - 3*s, cy + shelf_y*s + 3*s, (90, 55, 30))
                for i in range(8):
                    bx = cx - 60*s + i * 15*s
                    if random.random() < 0.85:
                        col = random.choice([(200, 60, 60), (60, 120, 200), (60, 160, 80),
                                             (200, 170, 60), (150, 80, 180), (240, 130, 60)])
                        arcade.draw_lrbt_rectangle_filled(bx, bx + 10*s, cy + shelf_y*s + 3*s, cy + shelf_y*s + 22*s, col)
        elif kind == RUG:
            arcade.draw_ellipse_filled(cx, cy, 240*s, 140*s, (200, 80, 100))
            arcade.draw_ellipse_filled(cx, cy, 200*s, 110*s, (240, 130, 150))
            arcade.draw_ellipse_filled(cx, cy, 160*s, 80*s, (200, 80, 100))
            arcade.draw_ellipse_filled(cx, cy, 120*s, 55*s, (240, 130, 150))
            arcade.draw_ellipse_filled(cx, cy, 80*s, 35*s, (200, 80, 100))
        elif kind == PLANT:
            arcade.draw_lrbt_rectangle_filled(cx - 25*s, cx + 25*s, cy - 60*s, cy - 20*s, (180, 90, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 30*s, cx + 30*s, cy - 20*s, cy - 10*s, (150, 70, 50))
            for ang in [-60, -30, 0, 30, 60]:
                rad = math.radians(ang)
                leaf_len = 70 * s
                ex = cx + math.sin(rad) * leaf_len
                ey = cy - 10*s + math.cos(rad) * leaf_len
                arcade.draw_line(cx, cy - 10*s, ex, ey, (40, 130, 60), int(6*s))
                arcade.draw_ellipse_filled(ex, ey, 22*s, 30*s, (60, 170, 90), ang)
        elif kind == FLOWER:
            arcade.draw_lrbt_rectangle_filled(cx - 15*s, cx + 15*s, cy - 40*s, cy, (180, 90, 60))
            arcade.draw_line(cx, cy, cx, cy + 30*s, (40, 130, 60), int(4*s))
            for i in range(6):
                a = i * math.tau / 6
                arcade.draw_circle_filled(cx + math.cos(a) * 12*s, cy + 30*s + math.sin(a) * 12*s, 7*s, (255, 100, 150))
            arcade.draw_circle_filled(cx, cy + 30*s, 6*s, (255, 220, 80))
        elif kind == CACTUS:
            arcade.draw_lrbt_rectangle_filled(cx - 20*s, cx + 20*s, cy - 50*s, cy - 30*s, (180, 90, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 12*s, cx + 12*s, cy - 30*s, cy + 50*s, (60, 150, 80))
            arcade.draw_lrbt_rectangle_filled(cx - 30*s, cx - 12*s, cy - 5*s, cy + 20*s, (60, 150, 80))
            arcade.draw_lrbt_rectangle_filled(cx + 12*s, cx + 30*s, cy - 15*s, cy + 10*s, (60, 150, 80))
            arcade.draw_line(cx, cy + 50*s, cx, cy + 60*s, (255, 80, 120), 2)
        elif kind == PICTURE:
            arcade.draw_lrbt_rectangle_filled(cx - 55*s, cx + 55*s, cy - 45*s, cy + 45*s, (200, 160, 80))
            arcade.draw_lrbt_rectangle_filled(cx - 45*s, cx + 45*s, cy - 35*s, cy + 35*s, (150, 200, 230))
            arcade.draw_circle_filled(cx + 20*s, cy + 18*s, 12*s, (255, 220, 100))
            arcade.draw_polygon_filled([
                (cx - 45*s, cy - 35*s), (cx - 15*s, cy),
                (cx + 10*s, cy - 20*s), (cx + 45*s, cy - 35*s)
            ], (100, 170, 100))
        elif kind == MIRROR:
            arcade.draw_lrbt_rectangle_filled(cx - 40*s, cx + 40*s, cy - 60*s, cy + 60*s, (180, 140, 80))
            arcade.draw_lrbt_rectangle_filled(cx - 32*s, cx + 32*s, cy - 52*s, cy + 52*s, (200, 225, 245))
            arcade.draw_lrbt_rectangle_filled(cx - 32*s, cx - 16*s, cy - 52*s, cy + 52*s, (230, 245, 255, 180))
            arcade.draw_lrbt_rectangle_filled(cx - 20*s, cx + 30*s, cy + 30*s, cy + 52*s, (230, 245, 255, 180))
        elif kind == CURTAINS:
            arcade.draw_lrbt_rectangle_filled(cx - 80*s, cx + 80*s, cy - 110*s, cy - 100*s, (120, 80, 40))
            for i in range(4):
                x = cx - 80*s + i * 40*s
                arcade.draw_lrbt_rectangle_filled(x, x + 30*s, cy - 100*s, cy + 110*s,
                                                  (180, 120, 70) if i % 2 == 0 else (200, 140, 90))
        elif kind == CHANDELIER:
            arcade.draw_line(cx, cy + 60*s, cx, cy + 90*s, (90, 70, 60), int(3*s))
            arcade.draw_ellipse_filled(cx, cy + 40*s, 120*s, 30*s, (200, 160, 60))
            for i in range(5):
                a = i * math.tau / 5
                lx = cx + math.cos(a) * 45*s
                ly = cy + 40*s + math.sin(a) * 15*s
                arcade.draw_circle_filled(lx, ly, 8*s, (255, 220, 120))
                arcade.draw_circle_filled(lx, ly, 20*s, (255, 220, 120, 50))
        elif kind == CLOCK:
            arcade.draw_circle_filled(cx, cy, 35*s, (240, 240, 220))
            arcade.draw_circle_outline(cx, cy, 35*s, (80, 60, 40), 3)
            hour = math.radians(360 * (self.t * 0.01 % 1))
            minute = math.radians(360 * (self.t * 0.1 % 1))
            arcade.draw_line(cx, cy, cx + math.sin(hour) * 18*s, cy + math.cos(hour) * 18*s, (40, 30, 20), 3)
            arcade.draw_line(cx, cy, cx + math.sin(minute) * 26*s, cy + math.cos(minute) * 26*s, (40, 30, 20), 2)
        elif kind == LAMP:
            arcade.draw_lrbt_rectangle_filled(cx - 4*s, cx + 4*s, cy - 60*s, cy + 20*s, (90, 70, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 20*s, cx + 20*s, cy - 70*s, cy - 60*s, (60, 40, 30))
            arcade.draw_triangle_filled(cx - 30*s, cy + 20*s, cx + 30*s, cy + 20*s, cx, cy + 60*s, (255, 230, 150))
            arcade.draw_circle_filled(cx, cy + 30*s, 40*s, (255, 220, 120, 60))
        elif kind == FLOOR_LAMP:
            arcade.draw_lrbt_rectangle_filled(cx - 4*s, cx + 4*s, cy - 80*s, cy + 30*s, (90, 70, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 25*s, cx + 25*s, cy - 90*s, cy - 80*s, (60, 40, 30))
            arcade.draw_triangle_filled(cx - 35*s, cy + 30*s, cx + 35*s, cy + 30*s, cx, cy + 85*s, (255, 230, 150))
            arcade.draw_circle_filled(cx, cy + 55*s, 45*s, (255, 220, 120, 60))
        elif kind == CAT:
            arcade.draw_ellipse_filled(cx, cy, 100*s, 60*s, (240, 170, 110))
            arcade.draw_ellipse_filled(cx - 40*s, cy + 25*s, 50*s, 46*s, (240, 170, 110))
            arcade.draw_triangle_filled(cx - 60*s, cy + 45*s, cx - 45*s, cy + 45*s, cx - 52*s, cy + 70*s, (240, 170, 110))
            arcade.draw_triangle_filled(cx - 35*s, cy + 45*s, cx - 20*s, cy + 45*s, cx - 27*s, cy + 70*s, (240, 170, 110))
            arcade.draw_circle_filled(cx - 45*s, cy + 28*s, 4*s, (40, 30, 20))
            arcade.draw_circle_filled(cx - 30*s, cy + 28*s, 4*s, (40, 30, 20))
            arcade.draw_circle_filled(cx - 37*s, cy + 18*s, 3*s, (255, 150, 150))
        elif kind == DOG:
            arcade.draw_ellipse_filled(cx, cy, 110*s, 70*s, (160, 110, 70))
            arcade.draw_ellipse_filled(cx - 40*s, cy + 30*s, 55*s, 50*s, (160, 110, 70))
            arcade.draw_triangle_filled(cx - 62*s, cy + 55*s, cx - 42*s, cy + 55*s, cx - 52*s, cy + 80*s, (100, 70, 40))
            arcade.draw_triangle_filled(cx - 38*s, cy + 55*s, cx - 18*s, cy + 55*s, cx - 28*s, cy + 80*s, (100, 70, 40))
            arcade.draw_circle_filled(cx - 50*s, cy + 32*s, 4*s, (30, 20, 10))
            arcade.draw_circle_filled(cx - 30*s, cy + 32*s, 4*s, (30, 20, 10))
            arcade.draw_ellipse_filled(cx - 40*s, cy + 18*s, 20*s, 14*s, (220, 180, 150))
        elif kind == TEDDY:
            arcade.draw_circle_filled(cx, cy - 30*s, 35*s, (200, 150, 100))
            arcade.draw_circle_filled(cx, cy + 20*s, 30*s, (200, 150, 100))
            arcade.draw_circle_filled(cx - 30*s, cy + 35*s, 12*s, (200, 150, 100))
            arcade.draw_circle_filled(cx + 30*s, cy + 35*s, 12*s, (200, 150, 100))
            arcade.draw_circle_filled(cx - 10*s, cy + 25*s, 3*s, (40, 30, 20))
            arcade.draw_circle_filled(cx + 10*s, cy + 25*s, 3*s, (40, 30, 20))
            arcade.draw_circle_filled(cx, cy + 15*s, 5*s, (100, 60, 40))
            arcade.draw_ellipse_filled(cx, cy - 30*s, 22*s, 16*s, (240, 220, 190))
        elif kind == TV:
            arcade.draw_lrbt_rectangle_filled(cx - 80*s, cx + 80*s, cy - 40*s, cy + 40*s, (30, 30, 40))
            arcade.draw_lrbt_rectangle_outline(cx - 80*s, cx + 80*s, cy - 40*s, cy + 40*s, (80, 80, 90), 3)
            arcade.draw_lrbt_rectangle_filled(cx - 72*s, cx + 72*s, cy - 32*s, cy + 32*s, (60, 80, 120))
            arcade.draw_lrbt_rectangle_filled(cx - 60*s, cx - 30*s, cy - 30*s, cy + 30*s, (120, 160, 220, 120))
            arcade.draw_lrbt_rectangle_filled(cx - 40*s, cx + 40*s, cy - 60*s, cy - 55*s, (60, 60, 70))
            arcade.draw_lrbt_rectangle_filled(cx - 15*s, cx + 15*s, cy - 70*s, cy - 60*s, (50, 50, 60))
        elif kind == COMPUTER:
            arcade.draw_lrbt_rectangle_filled(cx - 60*s, cx + 60*s, cy - 20*s, cy + 40*s, (30, 30, 40))
            arcade.draw_lrbt_rectangle_filled(cx - 52*s, cx + 52*s, cy - 14*s, cy + 34*s, (60, 140, 200))
            arcade.draw_lrbt_rectangle_filled(cx - 40*s, cx + 40*s, cy - 35*s, cy - 20*s, (80, 80, 90))
            arcade.draw_lrbt_rectangle_filled(cx - 10*s, cx + 10*s, cy - 60*s, cy - 35*s, (60, 60, 70))
            arcade.draw_lrbt_rectangle_filled(cx - 30*s, cx + 30*s, cy - 65*s, cy - 60*s, (60, 60, 70))
        elif kind == BOOK_PILE:
            for i in range(5):
                y = cy - 20*s + i * 9*s
                col = [(200, 60, 60), (60, 120, 200), (60, 160, 80), (200, 170, 60), (150, 80, 180)][i]
                arcade.draw_lrbt_rectangle_filled(cx - 40*s + i * 3*s, cx + 40*s - i * 3*s,
                                                  y, y + 7*s, col)
                arcade.draw_lrbt_rectangle_outline(cx - 40*s + i * 3*s, cx + 40*s - i * 3*s,
                                                   y, y + 7*s, (40, 30, 20), 1)
        elif kind == CUSHION:
            arcade.draw_ellipse_filled(cx, cy, 70*s, 50*s, (240, 130, 150))
            arcade.draw_ellipse_outline(cx, cy, 70*s, 50*s, (200, 90, 110), 3)
        elif kind == FIREPLACE:
            arcade.draw_lrbt_rectangle_filled(cx - 100*s, cx + 100*s, cy - 90*s, cy + 40*s, (120, 80, 60))
            arcade.draw_lrbt_rectangle_outline(cx - 100*s, cx + 100*s, cy - 90*s, cy + 40*s, (80, 50, 30), 4)
            arcade.draw_lrbt_rectangle_filled(cx - 80*s, cx + 80*s, cy - 90*s, cy + 20*s, (30, 20, 20))
            fl = 0.8 + 0.2 * math.sin(self.t * 9 + cx)
            arcade.draw_polygon_filled([
                (cx - 40*s, cy - 90*s), (cx - 20*s, cy - 30*s * fl),
                (cx, cy - 10*s * fl), (cx + 20*s, cy - 30*s * fl),
                (cx + 40*s, cy - 90*s),
            ], (255, 140, 40))
            arcade.draw_polygon_filled([
                (cx - 25*s, cy - 90*s), (cx, cy - 30*s * fl), (cx + 25*s, cy - 90*s),
            ], (255, 220, 80))
            arcade.draw_lrbt_rectangle_filled(cx - 100*s, cx + 100*s, cy + 40*s, cy + 50*s, (140, 90, 60))
            arcade.draw_lrbt_rectangle_filled(cx - 50*s, cx + 50*s, cy + 50*s, cy + 70*s, (140, 90, 60))
        elif kind == FISHBOWL:
            arcade.draw_ellipse_filled(cx, cy - 20*s, 80*s, 60*s, (180, 220, 240, 180))
            arcade.draw_ellipse_outline(cx, cy - 20*s, 80*s, 60*s, (120, 160, 180), 3)
            arcade.draw_ellipse_filled(cx, cy - 45*s, 70*s, 20*s, (200, 230, 245))
            for i in range(3):
                fx = cx - 20*s + i * 20*s
                fy = cy - 30*s + math.sin(self.t * 3 + i) * 6*s
                arcade.draw_ellipse_filled(fx, fy, 14*s, 8*s, (255, 140, 60))
                arcade.draw_triangle_filled(fx - 7*s, fy, fx - 14*s, fy + 5*s, fx - 14*s, fy - 5*s, (255, 140, 60))
            arcade.draw_circle_filled(cx, cy - 55*s, 3*s, (255, 255, 255, 200))
            arcade.draw_circle_filled(cx - 10*s, cy - 5*s, 3*s, (255, 255, 255, 200))
        elif kind == GUITAR:
            arcade.draw_ellipse_filled(cx, cy - 40*s, 50*s, 70*s, (180, 110, 60))
            arcade.draw_ellipse_filled(cx, cy - 40*s, 30*s, 45*s, (240, 220, 190))
            arcade.draw_circle_filled(cx, cy - 40*s, 12*s, (60, 40, 30))
            arcade.draw_lrbt_rectangle_filled(cx - 5*s, cx + 5*s, cy - 5*s, cy + 55*s, (110, 70, 40))
            arcade.draw_lrbt_rectangle_filled(cx - 8*s, cx + 8*s, cy + 55*s, cy + 70*s, (60, 40, 30))
            for i in range(6):
                arcade.draw_line(cx - 4*s + i * 1.5*s, cy - 5*s, cx - 4*s + i * 1.5*s, cy + 55*s, (200, 190, 170), 1)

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
            arcade.draw_text(ITEM_NAMES[slot.kind],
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
                    self.close()
                    return

            if x < PALETTE_W:
                for slot in self._palette_slots():
                    if slot.y < -50 or slot.y > SCREEN_HEIGHT - 40:
                        continue
                    if slot.contains(x, y):
                        self.selected_palette = slot
                        self.message = f"Выбрано: {ITEM_NAMES[slot.kind]}"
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
                self.message = f"{ITEM_NAMES[kind]} добавлен"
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
            self.close()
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
        super().on_close()


def main():
    window = RoomGame()
    arcade.run()


if __name__ == "__main__":
    main()