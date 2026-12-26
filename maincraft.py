import math
import random
import json
import os
import hashlib

import arcade

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_TITLE = "Minecraft 2D Deluxe"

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


class MiniMinecraft(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        self.bg_color = (18, 28, 58)  # ночное зимнее небо
        arcade.set_background_color(self.bg_color)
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
                self.close()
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
            self.close()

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
        self.set_caption(f"Minecraft 2D Deluxe — {login}")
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
        super().on_close()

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
                                      (self.bg_color[0] + 8,
                                       self.bg_color[1] + 12,
                                       self.bg_color[2] + 34))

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
                self.close()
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



def main():
    window = MiniMinecraft()
    arcade.run()


if __name__ == "__main__":
    main()