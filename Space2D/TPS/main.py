import os
import random
import sys
import pygame
import math
import json

# Get the directory where main.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Initialize Pygame
pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 150, 255)
GRAY = (50, 50, 50)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
DARK_GRAY = (30, 30, 30)

pygame.event.pump() # Help window focus before entering fullscreen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
pygame.mixer.init()
pygame.mixer.set_num_channels(32)
pygame.display.set_caption("Space 2D Shooter")
clock = pygame.time.Clock()

# --- HELPER FUNCTIONS ---
def load_image(path, size, color):
    try:
        img = pygame.image.load(path).convert_alpha()
        return pygame.transform.scale(img, size)
    except:
        # This will print the full path to help you verify where the images should be placed
        print(f"MISSING ASSET: {os.path.abspath(path)}")
        surf = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.circle(surf, color, (size[0]//2, size[1]//2), size[0]//2)
        pygame.draw.rect(surf, BLACK, (size[0]*0.7, size[1]*0.4, size[0]*0.3, size[1]*0.2))
        return surf

def load_sound(path):
    if not os.path.exists(path):
        print(f"FILE NOT FOUND: {os.path.abspath(path)}")
        return None
    try:
        return pygame.mixer.Sound(path)
    except Exception as e:
        print(f"ERROR LOADING {os.path.basename(path)}: {e}")
        return None

def play_music(path):
    if not os.path.exists(path):
        print(f"MUSIC FILE NOT FOUND: {os.path.abspath(path)}")
        return
    try:
        pygame.mixer.music.load(path)
        pygame.mixer.music.play(-1)
    except Exception as e:
        print(f"ERROR PLAYING MUSIC: {e}")

def save_game(coins, owned_skins, best_level):
    try:
        data = {
            "coins": coins,
            "owned_skins": owned_skins,
            "best_level": best_level
        }
        with open(os.path.join(BASE_DIR, "save_data.json"), "w") as f:
            json.dump(data, f)
    except:
        pass

def load_game():
    data = {"coins": 2500, "owned_skins": [0], "best_level": 1}
    try:
        # Legacy migration for best_level.txt
        txt_path = os.path.join(BASE_DIR, "best_level.txt")
        if os.path.exists(txt_path) and not os.path.exists(os.path.join(BASE_DIR, "save_data.json")):
            with open(txt_path, "r") as f:
                data["best_level"] = int(f.read())

        path = os.path.join(BASE_DIR, "save_data.json")
        if os.path.exists(path):
            with open(path, "r") as f:
                data = json.load(f)
    except:
        pass
    return data

# Assets
PLAYER_IMG = load_image(os.path.join(BASE_DIR, "Images", "player.png"), (50, 50), BLUE)
ENEMY_IMG = load_image(os.path.join(BASE_DIR, "Images", "enemy.png"), (40, 40), RED)
SMALL_EXPLOSION_IMGS = [load_image(os.path.join(BASE_DIR, "Images", f"explosion{i}.png"), (50, 50), YELLOW) for i in range(1, 9)]
LARGE_EXPLOSION_IMGS = [load_image(os.path.join(BASE_DIR, "Images", f"explosion{i}.png"), (150, 150), YELLOW) for i in range(1, 9)]
SLIME_IMG = load_image(os.path.join(BASE_DIR, "Images", "slime.png"), (40, 40), (0, 255, 100))
SHOOTER_IMG = load_image(os.path.join(BASE_DIR, "Images", "shooter.png"), (45, 45), (150, 0, 255))
FAST_BULLET_IMG = load_image(os.path.join(BASE_DIR, "Images", "FastBullet.png"), (40, 20), BLUE)
RIFLE_BULLET_IMG = load_image(os.path.join(BASE_DIR, "Images", "riflebullet.png"), (60, 40), BLUE)
SHOTGUN_BULLET_IMG = load_image(os.path.join(BASE_DIR, "Images", "ShotgunBullet.png"), (40, 32), (0, 255, 0))
SNIPER_BULLET_IMG = load_image(os.path.join(BASE_DIR, "Images", "SniperBullet.png"), (50, 25), ORANGE)
LEVEL_DOOR_IMG = load_image(os.path.join(BASE_DIR, "Images", "LevelDoor.png"), (60, 60), YELLOW)
LIFE_IMG = load_image(os.path.join(BASE_DIR, "Images", "live.png"), (30, 30), RED)
BOSS_IMG = load_image(os.path.join(BASE_DIR, "Images", "boss.png"), (100, 100), RED)
BOSS2_IMG = load_image(os.path.join(BASE_DIR, "Images", "boss2.png"), (120, 120), RED)
BOSS3_IMG = load_image(os.path.join(BASE_DIR, "Images", "boss3.png"), (120, 120), RED)
ROCK_IMG = load_image(os.path.join(BASE_DIR, "Images", "rock.png"), (40, 40), GRAY)
SHOCKWAVE_IMG = load_image(os.path.join(BASE_DIR, "Images", "shockwave.png"), (120, 60), WHITE)
POWERUP_RANDOM_IMG = load_image(os.path.join(BASE_DIR, "Images", "randombullets.png"), (30, 30), YELLOW)
POWERUP_AMMO_IMG = load_image(os.path.join(BASE_DIR, "Images", "amo.png"), (30, 30), BLUE)
POWERUP_LIFE_IMG = load_image(os.path.join(BASE_DIR, "Images", "live.png"), (30, 30), RED)
ASTEROID_IMG = load_image(os.path.join(BASE_DIR, "Images", "asteroid.png"), (60, 60), GRAY)
ASTEROID_DOWN_FRAMES = [load_image(os.path.join(BASE_DIR, "Images", f"asteroid_down_{i:02d}.png"), (60, 60), GRAY) for i in range(8)]
ASTEROID_SIDE_FRAMES = [load_image(os.path.join(BASE_DIR, "Images", f"asteroid_side_{i:02d}.png"), (40, 40), GRAY) for i in range(8)]
BASE_MAP_IMG = load_image(os.path.join(BASE_DIR, "Images", "base.png"), (SCREEN_WIDTH, SCREEN_HEIGHT), DARK_GRAY)
PROTECT_IMG = load_image(os.path.join(BASE_DIR, "Images", "asteroidfallbase.png"), (SCREEN_WIDTH, 150), (0, 200, 0))
SKIN1_IMG = load_image(os.path.join(BASE_DIR, "Images", "skin1.png"), (50, 50), BLUE)
SKIN2_IMG = load_image(os.path.join(BASE_DIR, "Images", "skin2.png"), (50, 50), BLUE)
SKIN3_IMG = load_image(os.path.join(BASE_DIR, "Images", "skin3.png"), (50, 50), BLUE)
SND_LASER = load_sound(os.path.join(BASE_DIR, "Sound", "laser.mp3"))
SND_SHOTGUN = load_sound(os.path.join(BASE_DIR, "Sound", "shotgunlaser.mp3"))
SND_SNIPER = load_sound(os.path.join(BASE_DIR, "Sound", "sniperlaser.mp3"))
SND_HIT = load_sound(os.path.join(BASE_DIR, "Sound", "hit.wav"))
SND_LEVEL_UP = load_sound(os.path.join(BASE_DIR, "Sound", "level.wav"))
SND_RAILGUN = load_sound(os.path.join(BASE_DIR, "Sound", "railgunbullet.mp3"))
SND_BUY = load_sound(os.path.join(BASE_DIR, "Sound", "buy.mp3"))
SND_SELECT = load_sound(os.path.join(BASE_DIR, "Sound", "select.mp3"))

# Weapon Definitions
WEAPONS = [
    {"name": "Fast Repeater", "cooldown": 150, "speed": 12, "count": 1, "spread": 0, "bullet_img": FAST_BULLET_IMG, "mag_size": 30, "reload_time": 1500, "shake": 2, "damage": 1, "sound": SND_LASER},
    {"name": "Shotgun", "cooldown": 800, "speed": 8, "count": 5, "spread": 10, "bullet_img": SHOTGUN_BULLET_IMG, "mag_size": 8, "reload_time": 2000, "shake": 5, "damage": 1, "sound": SND_SHOTGUN},
    {"name": "Heavy Sniper", "cooldown": 1200, "speed": 22, "count": 1, "spread": 0, "bullet_img": SNIPER_BULLET_IMG, "mag_size": 5, "reload_time": 2500, "shake": 12, "damage": 2, "sound": SND_SNIPER},
    {"name": "Railgun", "cooldown": 2000, "speed": 30, "count": 1, "spread": 0, "bullet_img": RIFLE_BULLET_IMG, "mag_size": 1, "reload_time": 5000, "shake": 25, "damage": 10, "sound": SND_RAILGUN}
]

# --- CLASSES ---
class Player(pygame.sprite.Sprite):
    def __init__(self, lives, img=PLAYER_IMG):
        super().__init__()
        self.base_image = img
        self.image = self.base_image.copy()
        self.rect = self.image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.pos = pygame.math.Vector2(self.rect.center)
        self.speed = 5
        self.weapon_index = 0
        self.last_shot_time = -999999 # Guaranteed first shot availability
        self.weapon_ammo = [w["mag_size"] for w in WEAPONS]
        self.is_reloading = False
        self.reload_start_time = 0
        self.angle = 0
        self.slow_timer = 0
        self.lives = lives
        self.is_charging_railgun = False
        self.railgun_charge_start = 0
        # Jump mechanics for Boss 2
        self.is_jumping = False
        self.jump_v = 0
        self.jump_offset = 0

    def update(self):
        now = pygame.time.get_ticks()
        self.speed = 5
        if now < self.slow_timer:
            self.speed = 2.5 # Slower speed when slimed

        keys = pygame.key.get_pressed()
        move_vec = pygame.math.Vector2(0, 0)
        if keys[pygame.K_w]: move_vec.y -= 1
        if keys[pygame.K_s]: move_vec.y += 1
        if keys[pygame.K_a]: move_vec.x -= 1
        if keys[pygame.K_d]: move_vec.x += 1
        
        if keys[pygame.K_SPACE] and not self.is_jumping:
            self.is_jumping = True
            self.jump_v = 12
            
        if self.is_jumping:
            self.jump_offset += self.jump_v
            self.jump_v -= 0.8
            if self.jump_offset <= 0:
                self.jump_offset = 0
                self.is_jumping = False

        if move_vec.length() > 0:
            self.pos += move_vec.normalize() * self.speed
        
        self.pos.x = max(25, min(SCREEN_WIDTH - 25, self.pos.x))
        self.pos.y = max(25, min(SCREEN_HEIGHT - 25, self.pos.y))

        if self.is_reloading:
            now = pygame.time.get_ticks()
            if now - self.reload_start_time >= WEAPONS[self.weapon_index]["reload_time"]:
                self.weapon_ammo[self.weapon_index] = WEAPONS[self.weapon_index]["mag_size"]
                self.is_reloading = False

        mouse_x, mouse_y = pygame.mouse.get_pos()
        self.angle = math.degrees(math.atan2(-(mouse_y - self.pos.y), mouse_x - self.pos.x))
        self.image = pygame.transform.rotate(self.base_image, self.angle)
        # Apply visual vertical offset for jumping
        self.rect = self.image.get_rect(center=(self.pos.x, self.pos.y - self.jump_offset))

    def start_reload(self):
        if not self.is_reloading and self.weapon_ammo[self.weapon_index] < WEAPONS[self.weapon_index]["mag_size"]:
            self.is_reloading = True
            self.reload_start_time = pygame.time.get_ticks()

class EnemyBullet(pygame.sprite.Sprite):
    def __init__(self, pos, angle, speed, img):
        super().__init__()
        self.image = pygame.transform.rotate(img, angle)
        self.rect = self.image.get_rect(center=pos)
        self.velocity = pygame.math.Vector2(speed, 0).rotate(-angle)
        self.pos = pygame.math.Vector2(pos)

    def update(self):
        self.pos += self.velocity
        self.rect.center = self.pos
        if not screen.get_rect().inflate(100, 100).contains(self.rect):
            self.kill()

class Bullet(pygame.sprite.Sprite):
    def __init__(self, pos, angle, speed, img, damage, is_railgun=False, is_rifle=False):
        super().__init__()
        self.base_rotated_image = pygame.transform.rotate(img, angle)
        self.image = self.base_rotated_image.copy()
        self.rect = self.image.get_rect(center=pos)
        self.damage = damage
        self.velocity = pygame.math.Vector2(speed, 0).rotate(-angle)
        self.pos = pygame.math.Vector2(pos)
        self.is_railgun = is_railgun
        self.is_rifle = is_rifle

    def update(self):
        self.pos += self.velocity
        self.rect.center = self.pos
        if self.is_rifle:
            # Reset to clean rotated image before tinting to prevent washing out to white
            self.image = self.base_rotated_image.copy()
            random_col = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
            self.image.fill(random_col, special_flags=pygame.BLEND_RGB_MULT)
            
        if not screen.get_rect().inflate(100, 100).contains(self.rect):
            self.kill()

class Enemy(pygame.sprite.Sprite):
    def __init__(self, player, img=ENEMY_IMG, speed_mult=1.0):
        super().__init__()
        self.base_image = img
        self.image = self.base_image.copy()
        self.rect = self.image.get_rect()
        side = random.choice(['top', 'bottom', 'left', 'right'])
        if side == 'top': self.rect.midbottom = (random.randint(0, SCREEN_WIDTH), 0)
        elif side == 'bottom': self.rect.midtop = (random.randint(0, SCREEN_WIDTH), SCREEN_HEIGHT)
        elif side == 'left': self.rect.midright = (0, random.randint(0, SCREEN_HEIGHT))
        else: self.rect.midleft = (SCREEN_WIDTH, random.randint(0, SCREEN_HEIGHT))
        self.pos = pygame.math.Vector2(self.rect.center)
        self.player = player
        self.speed_mult = speed_mult
        self.speed = random.uniform(1.5, 3.0) * speed_mult
        self.damage = 20 # 5 hits to kill the robot (100/5)
        self.health = 1
        self.coin_value = 10

    def update(self):
        dir_vec = self.player.pos - self.pos
        if dir_vec.length() > 0:
            self.pos += dir_vec.normalize() * self.speed
        
        rel_x, rel_y = self.player.pos.x - self.pos.x, self.player.pos.y - self.pos.y
        angle = math.degrees(math.atan2(-rel_y, rel_x))
        self.image = pygame.transform.rotate(self.base_image, angle)
        self.rect.center = self.pos

class SlimeEnemy(Enemy):
    def __init__(self, player, speed_mult=1.0):
        super().__init__(player, img=SLIME_IMG, speed_mult=speed_mult)
        self.speed = 2.0 * speed_mult
        self.coin_value = 5
        self.is_jumping = False
        self.attached = False
        self.attach_time = 0
        self.offset = pygame.math.Vector2(0, 0)

    def update(self):
        now = pygame.time.get_ticks()
        if self.attached:
            self.pos = self.player.pos + self.offset
            self.player.slow_timer = now + 100 # Keep slowing player
            if now - self.attach_time > 3000:
                self.kill()
        else:
            dir_vec = self.player.pos - self.pos
            dist = dir_vec.length()
            
            if dist < 150 and not self.is_jumping:
                self.is_jumping = True
                self.speed = 7.0 * self.speed_mult # Jump speed
            
            if dist > 0:
                self.pos += dir_vec.normalize() * self.speed
            
            # Collision check for sticking
            if self.rect.colliderect(self.player.rect):
                self.attached = True
                self.attach_time = now
                self.offset = self.pos - self.player.pos

        angle = math.degrees(math.atan2(-(self.player.pos.y - self.pos.y), self.player.pos.x - self.pos.x))
        self.image = pygame.transform.rotate(self.base_image, angle)
        self.rect.center = self.pos
        self.rect.center = self.pos

class ShootingEnemy(Enemy):
    def __init__(self, player, bullet_group, all_sprites, speed_mult=1.0):
        super().__init__(player, img=SHOOTER_IMG, speed_mult=speed_mult)
        self.speed = 1.5 * speed_mult
        self.last_shot = 0
        self.bullet_group = bullet_group
        self.all_sprites = all_sprites
        self.health = 2
        self.coin_value = 20
        self.damage = 20 

    def update(self):
        now = pygame.time.get_ticks()
        dir_vec = self.player.pos - self.pos
        dist = dir_vec.length()

        # Stay at a distance
        if dist > 300:
            self.pos += dir_vec.normalize() * self.speed
        elif dist < 200:
            self.pos -= dir_vec.normalize() * self.speed

        # Shoot
        if now - self.last_shot > 2000:
            if SND_LASER: SND_LASER.play()
            angle = math.degrees(math.atan2(-(self.player.pos.y - self.pos.y), self.player.pos.x - self.pos.x))
            b = EnemyBullet(self.pos, angle, 5, FAST_BULLET_IMG)
            self.bullet_group.add(b)
            self.all_sprites.add(b)
            self.last_shot = now

        angle = math.degrees(math.atan2(-(self.player.pos.y - self.pos.y), self.player.pos.x - self.pos.x))
        self.image = pygame.transform.rotate(self.base_image, angle)
        self.rect.center = self.pos

class Boss(Enemy):
    def __init__(self, player, bullet_group, all_sprites, speed_mult=1.0):
        super().__init__(player, img=BOSS_IMG, speed_mult=speed_mult)
        self.max_health = 120
        self.health = self.max_health
        self.speed = 1.0 * speed_mult
        self.last_attack = pygame.time.get_ticks()
        self.phase = "idle"
        self.phase_timer = 0
        self.attack_index = 0
        self.burst_count = 0
        self.last_burst_shot = 0
        self.spiral_angle = 0
        self.last_spiral_shot = 0
        self.warning_start = 0
        self.bullet_group = bullet_group
        self.all_sprites = all_sprites
        self.name = "boss"
        self.damage = 20
        self.coin_value = 50
        self.is_warning = False # Used for Phase 0 ring visual

    def update(self):
        now = pygame.time.get_ticks()
        if self.phase == "idle":
            self.speed = (1.6 if self.health <= self.max_health // 2 else 1.0) * self.speed_mult
            super().update()
            attack_cd = 2000 if self.health <= self.max_health // 2 else 4000
            if now - self.last_attack > attack_cd:
                self.phase_timer = now
                if self.attack_index == 0: self.phase = "pre_ring"; self.is_warning = True
                elif self.attack_index == 1: self.phase = "pre_burst"
                elif self.attack_index == 2: self.phase = "spiral"

        elif self.phase == "pre_ring":
            if now - self.phase_timer > 1500:
                for angle in range(0, 360, 45):
                    b = EnemyBullet(self.pos, angle, 6, FAST_BULLET_IMG)
                    self.bullet_group.add(b); self.all_sprites.add(b)
                self.is_warning = False
                self.phase = "idle"
                self.last_attack = now
                self.attack_index = (self.attack_index + 1) % 3

        elif self.phase == "pre_burst":
            if now - self.phase_timer > 1000:
                self.phase = "burst"
                self.burst_count = 0
                self.last_burst_shot = 0

        elif self.phase == "burst":
            if now - self.last_burst_shot > 300 and self.burst_count < 3:
                angle = math.degrees(math.atan2(-(self.player.pos.y - self.pos.y), self.player.pos.x - self.pos.x))
                b = EnemyBullet(self.pos, angle, 9, FAST_BULLET_IMG)
                self.bullet_group.add(b); self.all_sprites.add(b)
                self.burst_count += 1
                self.last_burst_shot = now
            if self.burst_count >= 3:
                self.phase = "idle"
                self.last_attack = now
                self.attack_index = (self.attack_index + 1) % 3

        elif self.phase == "spiral":
            if now - self.last_spiral_shot > 80:
                self.spiral_angle += 18
                b1 = EnemyBullet(self.pos, self.spiral_angle, 5, FAST_BULLET_IMG)
                b2 = EnemyBullet(self.pos, self.spiral_angle + 180, 5, FAST_BULLET_IMG)
                self.bullet_group.add(b1, b2); self.all_sprites.add(b1, b2)
                self.last_spiral_shot = now
            if now - self.phase_timer > 2000:
                self.phase = "idle"
                self.last_attack = now
                self.attack_index = (self.attack_index + 1) % 3

        # Rotation handled by super().update() or here if standing still
        angle = math.degrees(math.atan2(-(self.player.pos.y - self.pos.y), self.player.pos.x - self.pos.x))
        self.image = pygame.transform.rotate(self.base_image, angle)
        self.rect.center = self.pos

class Boss2(Boss):
    def __init__(self, player, bullet_group, all_sprites, speed_mult=1.0):
        super().__init__(player, bullet_group, all_sprites, speed_mult)
        self.image = BOSS2_IMG
        self.base_image = BOSS2_IMG
        self.name = "kinetic behemoth"
        self.max_health = 150
        self.health = self.max_health
        self.b2_phase = "idle"
        self.b2_phase_timer = 0
        self.b2_attack_index = 0
        self.b2_targets = []

    def update(self):
        now = pygame.time.get_ticks()

        if self.b2_phase == "idle":
            self.speed = (1.7 if self.health <= self.max_health // 2 else 1.2) * self.speed_mult
            Enemy.update(self)
            attack_cd = 3000 if self.health <= self.max_health // 2 else 5000
            if now - self.last_attack > attack_cd:
                self.b2_phase_timer = now
                if self.b2_attack_index == 0:
                    # Attack 1: Kinetic Slam — shockwaves + falling rocks
                    self.b2_phase = "pre_slam"
                    self.is_warning = True
                    self.warning_start = now
                elif self.b2_attack_index == 1:
                    # Attack 2: Targeted Rock Barrage — rocks fall on player's position
                    self.b2_targets = [
                        (max(30, min(SCREEN_WIDTH - 30, int(self.player.pos.x + random.randint(-110, 110)))),
                         max(30, min(SCREEN_HEIGHT - 30, int(self.player.pos.y + random.randint(-110, 110)))))
                        for _ in range(4)
                    ]
                    self.b2_phase = "pre_rock"
                else:
                    # Attack 3: Ground Ring Slam — 8-way bullets + shockwaves
                    self.b2_phase = "pre_ring_slam"

        elif self.b2_phase == "pre_slam":
            # 1.2s warning (red pulsing circle via is_warning), then fire
            if now - self.b2_phase_timer > 1200:
                for _ in range(8):
                    rock_pos = (random.randint(50, SCREEN_WIDTH - 50), -50)
                    self.all_sprites.add(BossHazard(rock_pos, (0, 5), None, "asteroid"))
                self.is_warning = False
                self.b2_phase = "idle"
                self.last_attack = now
                self.b2_attack_index = (self.b2_attack_index + 1) % 3

        elif self.b2_phase == "pre_rock":
            # 1.5s warning showing red X markers, then drop rocks onto those spots
            if now - self.b2_phase_timer > 1500:
                for tx, ty in self.b2_targets:
                    self.all_sprites.add(BossHazard((tx, -30), (0, 6), None, "asteroid"))
                self.b2_phase = "idle"
                self.last_attack = now
                self.b2_attack_index = (self.b2_attack_index + 1) % 3

        elif self.b2_phase == "pre_ring_slam":
            # 1s warning with expanding orange circle, then 8-directional burst + shockwaves
            if now - self.b2_phase_timer > 1000:
                for i in range(8):
                    b = EnemyBullet(self.pos, i * 45, 7, FAST_BULLET_IMG)
                    self.bullet_group.add(b)
                    self.all_sprites.add(b)
                self.b2_phase = "idle"
                self.last_attack = now
                self.b2_attack_index = (self.b2_attack_index + 1) % 3

        # Always update rotation to face player
        angle = math.degrees(math.atan2(-(self.player.pos.y - self.pos.y), self.player.pos.x - self.pos.x))
        self.image = pygame.transform.rotate(self.base_image, angle)
        self.rect.center = self.pos

class Boss3(Boss):
    def __init__(self, player, bullet_group, all_sprites, speed_mult=1.0):
        super().__init__(player, bullet_group, all_sprites, speed_mult)
        self.image = BOSS3_IMG
        self.base_image = BOSS3_IMG
        self.name = "prism sentinel"
        self.max_health = 220
        self.health = self.max_health
        self.beam_active = False
        self.phase = "IDLE"
        self.phase_timer = 0
        self.current_attack = 0
        self.burst_count = 0
        self.shot_timer = 0
        self.speed = 1.2 * speed_mult

    def update(self):
        now = pygame.time.get_ticks()
        
        if self.phase == "IDLE":
            # Follow player slowly
            dir_vec = self.player.pos - self.pos
            if dir_vec.length() > 0:
                self.pos += dir_vec.normalize() * self.speed
            if now - self.last_attack > 5000:
                self.current_attack = (self.current_attack + 1) % 3
                self.phase_timer = now
                if self.current_attack == 0:
                    self.phase = "PRE_BEAM"
                    self.pos = pygame.math.Vector2(random.choice([(50, 50), (SCREEN_WIDTH-50, 50), (50, SCREEN_HEIGHT-50), (SCREEN_WIDTH-50, SCREEN_HEIGHT-50)]))
                elif self.current_attack == 1:
                    self.phase = "SPIRAL"
                else:
                    self.phase = "BURST"
                    self.burst_count = 0
                self.last_attack = now

        elif self.phase == "PRE_BEAM":
            if now - self.phase_timer > 2000:
                self.phase = "BEAM"
                self.beam_active = True
                self.phase_timer = now

        elif self.phase == "BEAM":
            if now - self.phase_timer > 3000:
                self.beam_active = False
                self.phase = "IDLE"

        elif self.phase == "SPIRAL":
            # 1s warning (handled in draw), then 2s attack
            if now - self.phase_timer > 1000:
                if (now // 150) % 2 == 0:
                    angle_offset = (now / 5) % 360
                    for a in [0, 120, 240]:
                        b = EnemyBullet(self.pos, angle_offset + a, 5, FAST_BULLET_IMG)
                        self.bullet_group.add(b); self.all_sprites.add(b)
            if now - self.phase_timer > 4000:
                self.phase = "IDLE"

        elif self.phase == "BURST":
            # 1s warning, then 3 aimed shots
            if now - self.phase_timer > 1000 and self.burst_count < 3:
                if now - self.shot_timer > 600:
                    angle = math.degrees(math.atan2(-(self.player.pos.y - self.pos.y), self.player.pos.x - self.pos.x))
                    b = EnemyBullet(self.pos, angle, 9, FAST_BULLET_IMG)
                    self.bullet_group.add(b); self.all_sprites.add(b)
                    self.burst_count += 1
                    self.shot_timer = now
            if self.burst_count >= 3 and now - self.shot_timer > 1000:
                self.phase = "IDLE"

        angle = math.degrees(math.atan2(-(self.player.pos.y - self.pos.y), self.player.pos.x - self.pos.x))
        self.image = pygame.transform.rotate(self.base_image, angle)
        self.rect.center = self.pos

class BossHazard(pygame.sprite.Sprite):
    def __init__(self, pos, velocity, img, type):
        super().__init__()
        self.type = type  # "wave", "rock", or "asteroid"
        self.vel = pygame.math.Vector2(velocity)
        if self.type == "asteroid":
            if abs(self.vel.y) >= abs(self.vel.x):
                self.frames = ASTEROID_DOWN_FRAMES
                self.flip = False
            else:
                self.frames = ASTEROID_SIDE_FRAMES
                self.flip = self.vel.x < 0  # travelling left → flip right-facing sprite
            self.frame_index = 0
            self.last_frame_time = pygame.time.get_ticks()
            self.image = pygame.transform.flip(self.frames[0], self.flip, False)
        else:
            self.image = img
        self.rect = self.image.get_rect(center=pos)
        self.pos = pygame.math.Vector2(pos)

    def update(self):
        if self.type == "asteroid":
            now = pygame.time.get_ticks()
            if now - self.last_frame_time >= 80:
                self.frame_index = (self.frame_index + 1) % len(self.frames)
                self.image = pygame.transform.flip(self.frames[self.frame_index], self.flip, False)
                self.last_frame_time = now
        self.pos += self.vel
        self.rect.center = self.pos
        if not screen.get_rect().inflate(200, 200).contains(self.rect):
            self.kill()

class PrismBeam(pygame.sprite.Sprite):
    def __init__(self, start_pos):
        super().__init__()
        self.start_pos = start_pos
        # Predetermined Z-shape path
        self.points = [start_pos]
        if start_pos[0] < SCREEN_WIDTH // 2: # Left side
            self.points.extend([(800, 200), (0, 400), (800, 600)])
        else: # Right side
            self.points.extend([(0, 200), (800, 400), (0, 600)])
        
    def draw(self, surface):
        for i in range(len(self.points)-1):
            pygame.draw.line(surface, (0, 255, 255), self.points[i], self.points[i+1], 15)
            pygame.draw.line(surface, WHITE, self.points[i], self.points[i+1], 5)
            
    def draw_warning(self, surface):
        # Create a temporary surface for transparency
        warn_surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        for i in range(len(self.points)-1):
            pygame.draw.line(warn_surf, (0, 150, 255, 120), self.points[i], self.points[i+1], 10)
        surface.blit(warn_surf, (0, 0))

    def check_collision(self, player_rect):
        for i in range(len(self.points)-1):
            if player_rect.clipline(self.points[i], self.points[i+1]):
                return True
        return False

class Door(pygame.sprite.Sprite):
    def __init__(self, player_pos):
        super().__init__()
        self.image = LEVEL_DOOR_IMG
        # Randomize position while ensuring it's not too close to the reference point
        while True:
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            if pygame.math.Vector2(x, y).distance_to(player_pos) > 200: # Ensure door spawns a reasonable distance away
                break
        self.rect = self.image.get_rect(center=(x, y))

class Explosion(pygame.sprite.Sprite):
    def __init__(self, pos, images=SMALL_EXPLOSION_IMGS):
        super().__init__()
        self.images = images
        self.frame = 0
        self.image = self.images[self.frame]
        self.rect = self.image.get_rect(center=pos)
        self.last_update = pygame.time.get_ticks()
        self.frame_rate = 40  # Time in milliseconds between frames

    def update(self):
        now = pygame.time.get_ticks()
        if now - self.last_update > self.frame_rate:
            self.last_update = now
            self.frame += 1
            if self.frame == len(self.images):
                self.kill()
            else:
                self.image = self.images[self.frame]
                self.rect = self.image.get_rect(center=self.rect.center)

class PowerUp(pygame.sprite.Sprite):
    def __init__(self, pos, type):
        super().__init__()
        self.type = type # "LIFE", "AMMO", "RANDOM"
        if type == "LIFE": self.image = POWERUP_LIFE_IMG
        elif type == "AMMO": self.image = POWERUP_AMMO_IMG
        else: self.image = POWERUP_RANDOM_IMG
        self.rect = self.image.get_rect(center=pos)
        self.spawn_time = pygame.time.get_ticks()
        self.speed = 0

    def update(self):
        self.rect.y += self.speed
        if pygame.time.get_ticks() - self.spawn_time > 10000: # Disappear after 10s
            self.kill()

class Asteroid(pygame.sprite.Sprite):
    def __init__(self, speed_mult):
        super().__init__()
        self.frames = ASTEROID_DOWN_FRAMES
        self.frame_index = 0
        self.last_frame_time = pygame.time.get_ticks()
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect(center=(random.randint(50, SCREEN_WIDTH-50), -50))
        self.pos = pygame.math.Vector2(self.rect.center)
        self.speed = random.uniform(2.0, 4.0) * speed_mult
        self.drift = random.uniform(-1.5, 1.5)
        self.coin_value = 5
        self.health = 2

    def update(self):
        now = pygame.time.get_ticks()
        if now - self.last_frame_time >= 80:
            self.frame_index = (self.frame_index + 1) % len(self.frames)
            self.image = self.frames[self.frame_index]
            self.last_frame_time = now
        self.pos.y += self.speed
        self.pos.x += self.drift
        if self.pos.x < 20 or self.pos.x > SCREEN_WIDTH - 20:
            self.drift *= -1
        self.rect.center = self.pos
        if self.pos.y > SCREEN_HEIGHT + 50:
            self.kill()

# --- MAIN LOOP ---
def main():
    font = pygame.font.SysFont("Arial", 24, bold=True)
    state = "MENU"
    game_mode = "SURVIVAL" # SURVIVAL or ASTEROID
    
    # Load saved progress
    save_data = load_game()
    coins = save_data.get("coins", 0)
    owned_skins = save_data.get("owned_skins", [0])
    best_level = save_data.get("best_level", 1)
    equipped_skin = 0

    mission_msg = ""
    mission_timer = 0
    base_health = 100
    research_progress = 0
    screen_shake = 0
    muzzle_flash_timer = 0
    skin_data = [
        {"img": PLAYER_IMG, "cost": 0, "name": "Default"},
        {"img": SKIN1_IMG, "cost": 600, "name": "Skin 1"},
        {"img": SKIN2_IMG, "cost": 1800, "name": "Skin 2"},
        {"img": SKIN3_IMG, "cost": 4000, "name": "Skin 3"}
    ]

    # Menu Buttons
    play_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 250, 200, 50)
    settings_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 320, 200, 50)
    controls_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 390, 200, 50)
    shop_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 460, 200, 50)
    shop_back_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 520, 200, 40)
    quit_btn_menu = pygame.Rect(SCREEN_WIDTH - 120, SCREEN_HEIGHT - 60, 100, 40)
    general_back_btn = pygame.Rect(20, SCREEN_HEIGHT - 60, 100, 40)

    # Mode Buttons
    survival_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 250, 200, 50)
    asteroid_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 320, 200, 50)
    boss_rush_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 390, 200, 50)

    # Wave Select Buttons
    wave_btns = []
    for i in range(6):
        col, row = i % 2, i // 2
        wave_btns.append(pygame.Rect(SCREEN_WIDTH//2 - 110 + col*120, 220 + row*70, 100, 50))

    # Pause Buttons
    pause_btn = pygame.Rect(SCREEN_WIDTH - 50, 15, 35, 35)
    resume_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 400, 200, 50)
    menu_btn_pause = pygame.Rect(SCREEN_WIDTH//2 - 100, 470, 200, 50)

    # Difficulty Buttons
    easy_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 200, 200, 50)
    med_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 270, 200, 50)
    hard_btn = pygame.Rect(SCREEN_WIDTH//2 - 100, 340, 200, 50)
    
    # Volume Settings
    music_volume = 0.5
    sfx_volume = 0.5
    music_slider_rect = pygame.Rect(SCREEN_WIDTH//2 - 100, 250, 200, 15)
    sfx_slider_rect = pygame.Rect(SCREEN_WIDTH//2 - 100, 330, 200, 15)
    all_sounds = [SND_LASER, SND_SHOTGUN, SND_SNIPER, SND_HIT, SND_LEVEL_UP, SND_RAILGUN, SND_BUY, SND_SELECT]
    for snd in all_sounds: 
        if snd: snd.set_volume(sfx_volume)
    print(f"Sound Check: {len([s for s in all_sounds if s is not None])}/{len(all_sounds)} sounds loaded.")

    # Start Lobby Music (Make sure you have a file named lobbymusic.mp3 in your Sound folder)
    play_music(os.path.join(BASE_DIR, "Sound", "lobbymusic.wav"))
    pygame.mixer.music.set_volume(music_volume)

    player = None
    all_sprites = pygame.sprite.Group()
    bullets = pygame.sprite.Group()
    enemy_bullets = pygame.sprite.Group()
    boss_hazards = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    doors = pygame.sprite.Group()
    powerups = pygame.sprite.Group()
    
    enemies_to_spawn = 5
    enemies_spawned = 0
    menu_stars = [(random.randint(0, SCREEN_WIDTH), random.randint(0, SCREEN_HEIGHT)) for _ in range(50)]
    door_active = False
    last_spawn_time = 0

    # Difficulty Settings
    diff_settings = {
        "EASY": {"lives": 3, "spawn_delay": 1500, "speed": 0.7, "coin_mult": 0.5, "spawn_scale": 0.98, "speed_scale": 1.02},
        "MEDIUM": {"lives": 2, "spawn_delay": 1000, "speed": 1.0, "coin_mult": 1.0, "spawn_scale": 0.96, "speed_scale": 1.04},
        "HARD": {"lives": 1, "spawn_delay": 500, "speed": 1.6, "coin_mult": 2.0, "spawn_scale": 0.94, "speed_scale": 1.06}
    }
    current_diff = "MEDIUM"

    running = True
    while running:
        now = pygame.time.get_ticks()
        
        # Screen Shake Offset
        render_offset = [0, 0]
        if screen_shake > 0:
            render_offset = [random.randint(-screen_shake, screen_shake), random.randint(-screen_shake, screen_shake)]
            screen_shake -= 1

        # Background Handling
        bg_colors = [BLACK, (20, 20, 35), (35, 20, 20), (20, 35, 20)]
        current_bg = bg_colors[(level - 1) % len(bg_colors)] if state == "PLAYING" else BLACK
        screen.fill(current_bg)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if state == "MENU":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = event.pos
                    if play_btn.collidepoint(mouse_pos):
                        if SND_SELECT: SND_SELECT.play()
                        state = "MODE_SELECT"
                    elif settings_btn.collidepoint(mouse_pos):
                        if SND_SELECT: SND_SELECT.play()
                        state = "SETTINGS"
                    elif controls_btn.collidepoint(mouse_pos):
                        if SND_SELECT: SND_SELECT.play()
                        state = "CONTROLS"
                    elif shop_btn.collidepoint(mouse_pos):
                        if SND_SELECT: SND_SELECT.play()
                        state = "SHOP"
                    elif quit_btn_menu.collidepoint(mouse_pos):
                        running = False

            elif state == "MODE_SELECT":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if SND_SELECT: SND_SELECT.play()
                    if SND_SELECT: SND_SELECT.play()
                    if survival_btn.collidepoint(event.pos):
                        game_mode = "SURVIVAL"
                        state = "DIFFICULTY_SELECT"
                    elif asteroid_btn.collidepoint(event.pos):
                        game_mode = "ASTEROID"
                        state = "DIFFICULTY_SELECT"
                    elif boss_rush_btn.collidepoint(event.pos):
                        game_mode = "BOSS_RUSH"
                        state = "DIFFICULTY_SELECT"
                    elif general_back_btn.collidepoint(event.pos):
                        state = "MENU"

            elif state == "DIFFICULTY_SELECT":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if SND_SELECT: SND_SELECT.play()
                    if SND_SELECT: SND_SELECT.play()
                    if general_back_btn.collidepoint(event.pos):
                        state = "MODE_SELECT"
                    for btn, d_name in [(easy_btn, "EASY"), (med_btn, "MEDIUM"), (hard_btn, "HARD")]:
                        if btn.collidepoint(event.pos):
                            current_diff = d_name
                            state = "WAVE_SELECT"

            elif state == "WAVE_SELECT":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if SND_SELECT: SND_SELECT.play()
                    if general_back_btn.collidepoint(event.pos):
                        state = "DIFFICULTY_SELECT"
                        continue
                    
                    chosen_lvl = -1
                    if game_mode == "BOSS_RUSH":
                        for i in range(3):
                            if wave_btns[i].collidepoint(event.pos): chosen_lvl = i + 1
                    else:
                        waves = [1, 5, 10, 15, 20, 25]
                        for i in range(6):
                            if wave_btns[i].collidepoint(event.pos): chosen_lvl = waves[i]
                    
                    if chosen_lvl != -1:
                        level = chosen_lvl
                        enemies_spawned = 0
                        enemies_to_spawn = 5 + (level - 1) * 3
                        if game_mode == "BOSS_RUSH":
                            enemies_to_spawn = 1
                            play_music(os.path.join(BASE_DIR, "Sound", "bossmusic.mp3"))
                        
                        door_active = False
                        base_health = 100
                        research_progress = 0
                        mission_timer = now + 3000
                        bullets = pygame.sprite.Group()
                        enemy_bullets = pygame.sprite.Group()
                        enemies = pygame.sprite.Group()
                        doors = pygame.sprite.Group()
                        powerups = pygame.sprite.Group()
                        player = Player(diff_settings[current_diff]["lives"], skin_data[equipped_skin]["img"])
                        player.last_shot_time = pygame.time.get_ticks() - 10000 # Force shot availability
                        all_sprites = pygame.sprite.Group(player)
                        boss_hazards = pygame.sprite.Group()
                        if game_mode == "ASTEROID":
                            player.pos = pygame.math.Vector2(SCREEN_WIDTH//2, SCREEN_HEIGHT - 60)
                            mission_msg = "Protect the base from asteroids"
                        elif game_mode == "BOSS_RUSH":
                            mission_msg = f"BOSS RUSH: START AT BOSS {level}"
                        else:
                            mission_msg = "Kill every enemy you can"
                        state = "PLAYING"

            elif state == "PLAYING":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if pause_btn.collidepoint(event.pos):
                        if SND_SELECT: SND_SELECT.play()
                        state = "PAUSED"
                    
                    # Weapon Button Clicks (Mobile Support)
                    ui_w, ui_h, padding = 100, 40, 10
                    total_ui_w = 3 * ui_w + 2 * padding
                    start_x = (SCREEN_WIDTH - total_ui_w) // 2
                    for i in range(3):
                        rect = pygame.Rect(start_x + i * (ui_w + padding), SCREEN_HEIGHT - 50, ui_w, ui_h)
                        if rect.collidepoint(event.pos):
                            player.weapon_index = 3 if (i == 2 and equipped_skin == 3) else i
                            if SND_SELECT: SND_SELECT.play()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        state = "PAUSED"
                    if event.key == pygame.K_1: player.weapon_index = 0
                    if event.key == pygame.K_2: player.weapon_index = 1
                    if event.key == pygame.K_3: player.weapon_index = 3 if equipped_skin == 3 else 2
                    if event.key == pygame.K_r: player.start_reload()
            
            elif state in ["GAME_OVER", "CONTROLS"]:
                if event.type == pygame.MOUSEBUTTONDOWN: state = "MENU"
            
            elif state == "SETTINGS":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if not music_slider_rect.collidepoint(event.pos) and not sfx_slider_rect.collidepoint(event.pos):
                        if SND_SELECT: SND_SELECT.play()
                        state = "MENU"

            elif state == "PAUSED":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if SND_SELECT: SND_SELECT.play()
                    if resume_btn.collidepoint(event.pos):
                        state = "PLAYING"
                    elif menu_btn_pause.collidepoint(event.pos):
                        if SND_SELECT: SND_SELECT.play()
                        state = "MENU"
                        play_music(os.path.join(BASE_DIR, "Sound", "lobbymusic.wav"))
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        state = "PLAYING"

            elif state == "SHOP":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if shop_back_btn.collidepoint(event.pos):
                        if SND_SELECT: SND_SELECT.play()
                        state = "MENU"
                    for i, skin in enumerate(skin_data):
                        btn_rect = pygame.Rect(SCREEN_WIDTH//2 + 80, 140 + i * 100, 100, 40)
                        if btn_rect.collidepoint(event.pos):
                            if i in owned_skins:
                                if SND_SELECT: SND_SELECT.play()
                                equipped_skin = i
                            elif coins >= skin["cost"]:
                                if SND_BUY: SND_BUY.play()
                                coins -= skin["cost"]
                                owned_skins.append(i)
                                equipped_skin = i
                                save_game(coins, owned_skins, best_level)

        if state == "MENU":
            # Prettier Menu Background
            for star in menu_stars:
                pygame.draw.circle(screen, (100, 100, 100), star, 1)
            
            title = font.render("ULTRA TPS: WAVESTORM", True, WHITE)
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 200))
            
            best_txt = font.render(f"BEST LEVEL: {best_level}", True, YELLOW)
            screen.blit(best_txt, (SCREEN_WIDTH//2 - best_txt.get_width()//2, 150))

            mouse_pos = pygame.mouse.get_pos()
            # Draw buttons with hover effect
            for btn, txt in [(play_btn, "PLAY"), (settings_btn, "SETTINGS"), (controls_btn, "CONTROLS"), (shop_btn, "SHOP")]:
                is_hover = btn.collidepoint(mouse_pos)
                draw_btn = btn.inflate(10, 6) if is_hover else btn
                btn_color = (80, 80, 80) if is_hover else GRAY
                border_color = YELLOW if is_hover else WHITE
                
                pygame.draw.rect(screen, btn_color, draw_btn, border_radius=10)
                pygame.draw.rect(screen, border_color, draw_btn, 2, border_radius=10)
                label = font.render(txt, True, border_color)
                screen.blit(label, (draw_btn.centerx - label.get_width()//2, draw_btn.centery - label.get_height()//2))
            
            # Quit Button
            pygame.draw.rect(screen, (150, 0, 0), quit_btn_menu, border_radius=10)
            pygame.draw.rect(screen, WHITE, quit_btn_menu, 2, border_radius=10)
            quit_lbl = font.render("QUIT", True, WHITE)
            screen.blit(quit_lbl, (quit_btn_menu.centerx - quit_lbl.get_width()//2, quit_btn_menu.centery - quit_lbl.get_height()//2))
            pygame.mouse.set_visible(True)

        elif state == "MODE_SELECT":
            title = font.render("SELECT MISSION MODE", True, WHITE)
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 150))
            mouse_pos = pygame.mouse.get_pos()
            for btn, txt in [(survival_btn, "SURVIVAL"), (asteroid_btn, "ASTEROID FALL"), (boss_rush_btn, "BOSS RUSH")]:
                is_hover = btn.collidepoint(mouse_pos)
                draw_btn = btn.inflate(10, 6) if is_hover else btn
                pygame.draw.rect(screen, (80, 80, 80) if is_hover else GRAY, draw_btn, border_radius=10)
                pygame.draw.rect(screen, WHITE, draw_btn, 2, border_radius=10)
                label = font.render(txt, True, WHITE)
                screen.blit(label, (draw_btn.centerx - label.get_width()//2, draw_btn.centery - label.get_height()//2))
            
            # Back Button
            pygame.draw.rect(screen, GRAY, general_back_btn, border_radius=10)
            pygame.draw.rect(screen, WHITE, general_back_btn, 2, border_radius=10)
            back_label = font.render("BACK", True, WHITE)
            screen.blit(back_label, (general_back_btn.centerx - back_label.get_width()//2, general_back_btn.centery - back_label.get_height()//2))
            pygame.mouse.set_visible(True)

        elif state == "DIFFICULTY_SELECT":
            title = font.render("CHOOSE DIFFICULTY", True, WHITE)
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 100))
            mouse_pos = pygame.mouse.get_pos()
            for btn, txt, col in [(easy_btn, "EASY", BLUE), (med_btn, "MEDIUM", YELLOW), (hard_btn, "HARD", RED)]:
                is_hover = btn.collidepoint(mouse_pos)
                draw_btn = btn.inflate(10, 6) if is_hover else btn
                btn_col = (100, 100, 100) if is_hover else GRAY
                pygame.draw.rect(screen, btn_col, draw_btn, border_radius=10)
                pygame.draw.rect(screen, col if is_hover else WHITE, draw_btn, 2, border_radius=10)
                label = font.render(txt, True, col if is_hover else WHITE)
                screen.blit(label, (draw_btn.centerx - label.get_width()//2, draw_btn.centery - label.get_height()//2))
            
            # Back Button
            pygame.draw.rect(screen, GRAY, general_back_btn, border_radius=10)
            pygame.draw.rect(screen, WHITE, general_back_btn, 2, border_radius=10)
            back_label = font.render("BACK", True, WHITE)
            screen.blit(back_label, (general_back_btn.centerx - back_label.get_width()//2, general_back_btn.centery - back_label.get_height()//2))

        elif state == "WAVE_SELECT":
            title = font.render("START FROM WAVE", True, WHITE)
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 100))
            mouse_pos = pygame.mouse.get_pos()
            
            labels = ["Boss 1", "Boss 2", "Boss 3"] if game_mode == "BOSS_RUSH" else ["W1", "W5", "W10", "W15", "W20", "W25"]
            num_btns = 3 if game_mode == "BOSS_RUSH" else 6
            
            for i in range(num_btns):
                btn = wave_btns[i]
                is_hover = btn.collidepoint(mouse_pos)
                draw_btn = btn.inflate(10, 6) if is_hover else btn
                pygame.draw.rect(screen, (80, 80, 80) if is_hover else GRAY, draw_btn, border_radius=10)
                pygame.draw.rect(screen, WHITE, draw_btn, 2, border_radius=10)
                label = font.render(labels[i], True, WHITE)
                screen.blit(label, (draw_btn.centerx - label.get_width()//2, draw_btn.centery - label.get_height()//2))
            
            # Back Button
            pygame.draw.rect(screen, GRAY, general_back_btn, border_radius=10)
            pygame.draw.rect(screen, WHITE, general_back_btn, 2, border_radius=10)
            back_label = font.render("BACK", True, WHITE)
            screen.blit(back_label, (general_back_btn.centerx - back_label.get_width()//2, general_back_btn.centery - back_label.get_height()//2))

        elif state == "SETTINGS":
            title = font.render("AUDIO SETTINGS", True, YELLOW)
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 100))
            
            # Interaction Logic
            if pygame.mouse.get_pressed()[0]:
                mx, my = pygame.mouse.get_pos()
                if music_slider_rect.inflate(0, 20).collidepoint(mx, my):
                    music_volume = max(0, min(1, (mx - music_slider_rect.x) / music_slider_rect.width))
                    pygame.mixer.music.set_volume(music_volume)
                elif sfx_slider_rect.inflate(0, 20).collidepoint(mx, my):
                    sfx_volume = max(0, min(1, (mx - sfx_slider_rect.x) / sfx_slider_rect.width))
                    for snd in all_sounds:
                        if snd: snd.set_volume(sfx_volume)

            # Draw Music Slider
            m_label = font.render(f"Music Volume: {int(music_volume * 100)}%", True, WHITE)
            screen.blit(m_label, (music_slider_rect.x, music_slider_rect.y - 30))
            pygame.draw.rect(screen, GRAY, music_slider_rect)
            pygame.draw.rect(screen, BLUE, (music_slider_rect.x, music_slider_rect.y, music_slider_rect.width * music_volume, music_slider_rect.height))
            
            # Draw SFX Slider
            s_label = font.render(f"SFX Volume: {int(sfx_volume * 100)}%", True, WHITE)
            screen.blit(s_label, (sfx_slider_rect.x, sfx_slider_rect.y - 30))
            pygame.draw.rect(screen, GRAY, sfx_slider_rect)
            pygame.draw.rect(screen, BLUE, (sfx_slider_rect.x, sfx_slider_rect.y, sfx_slider_rect.width * sfx_volume, sfx_slider_rect.height))

            back_txt = font.render("CLICK OUTSIDE BARS TO GO BACK", True, GRAY)
            screen.blit(back_txt, (SCREEN_WIDTH//2 - back_txt.get_width()//2, 500))

        elif state == "CONTROLS":
            title = font.render("CONTROLS", True, YELLOW)
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 100))
            control_list = [
                "WASD - Move",
                "MOUSE - Aim & Shoot",
                "1, 2, 3 - Switch Weapons",
                "R - Reload",
                "Go through the Level Door to advance!"
            ]
            for i, line in enumerate(control_list):
                txt = font.render(line, True, WHITE)
                screen.blit(txt, (SCREEN_WIDTH//2 - txt.get_width()//2, 200 + i * 40))
            back_txt = font.render("CLICK ANYWHERE TO GO BACK", True, GRAY)
            screen.blit(back_txt, (SCREEN_WIDTH//2 - back_txt.get_width()//2, 500))
            
        elif state == "SHOP":
            title = font.render("SKIN SHOP", True, YELLOW)
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 50))
            coin_txt = font.render(f"COINS: {coins}", True, YELLOW)
            screen.blit(coin_txt, (SCREEN_WIDTH - 200, 30))
            
            mouse_pos = pygame.mouse.get_pos()
            for i, skin in enumerate(skin_data):
                rect = pygame.Rect(SCREEN_WIDTH//2 - 200, 120 + i * 100, 400, 80)
                pygame.draw.rect(screen, (50, 50, 50), rect, border_radius=10)
                pygame.draw.rect(screen, WHITE, rect, 2, border_radius=10)
                screen.blit(skin["img"], (rect.x + 20, rect.y + 15))
                
                # Centered Text Area (Between image and button)
                text_area_x = rect.x + 90
                name_txt = font.render(skin["name"], True, WHITE)
                screen.blit(name_txt, (text_area_x, rect.y + (15 if i == 3 else 25)))
                
                if i == 3: # Special text for Railgun
                    bonus_font = pygame.font.SysFont("Arial", 14, bold=True)
                    bonus_txt = bonus_font.render("NEW WEAPON GRANTED!", True, (0, 255, 255))
                    screen.blit(bonus_txt, (text_area_x, rect.y + 45))

                btn_rect = pygame.Rect(rect.right - 120, rect.y + 20, 100, 40)
                is_hover = btn_rect.collidepoint(mouse_pos)
                draw_btn = btn_rect.inflate(8, 4) if is_hover else btn_rect
                if i == equipped_skin:
                    btn_txt, btn_col = "EQUIPPED", BLUE
                elif i in owned_skins:
                    btn_txt, btn_col = "EQUIP", (0, 200, 0)
                else:
                    btn_txt, btn_col = str(skin["cost"]), ORANGE
                
                pygame.draw.rect(screen, btn_col, draw_btn, border_radius=5)
                lbl = font.render(btn_txt, True, WHITE)
                screen.blit(lbl, (draw_btn.centerx - lbl.get_width()//2, draw_btn.centery - lbl.get_height()//2))

            pygame.draw.rect(screen, GRAY, shop_back_btn, border_radius=10)
            pygame.draw.rect(screen, WHITE, shop_back_btn, 2, border_radius=10)
            back_lbl = font.render("BACK", True, WHITE)
            screen.blit(back_lbl, (shop_back_btn.centerx - back_lbl.get_width()//2, shop_back_btn.centery - back_lbl.get_height()//2))

        elif state == "PLAYING":
            # Mode specific movement lock
            if game_mode == "ASTEROID":
                player.pos.y = SCREEN_HEIGHT - 60
                # Preserving your manual S and D changes for horizontal movement
                keys = pygame.key.get_pressed()
                if keys[pygame.K_s]: player.pos.x -= player.speed
                if keys[pygame.K_d]: player.pos.x += player.speed
                
                # New Playstyle Feature: Research Super Move
                if research_progress >= 100 and keys[pygame.K_SPACE]:
                    research_progress = 0
                    all_sprites.add(Explosion(player.pos, LARGE_EXPLOSION_IMGS))
                    for e in enemies: e.kill() # Clear screen
                    if SND_LEVEL_UP: SND_LEVEL_UP.play()

                # Base Defense Logic: Detect asteroids that leaked past the player
                for e in enemies:
                    if isinstance(e, Asteroid) and e.rect.top > SCREEN_HEIGHT:
                        base_health -= 10
                        e.kill()
                
                if base_health <= 0:
                    state = "GAME_OVER"
                
                research_progress = min(100, research_progress)

            # Spawn Logic
            ds = diff_settings[current_diff]
            spawn_delay = ds["spawn_delay"] * (ds["spawn_scale"] ** (level - 1))
            speed_mult = ds["speed"] * (ds["speed_scale"] ** (level - 1))

            target_obj = player
            if enemies_spawned < enemies_to_spawn and now - last_spawn_time > spawn_delay:
                if game_mode == "ASTEROID":
                    e = Asteroid(speed_mult)
                elif level == 15:
                    if enemies_spawned == 0: # Spawn the boss once
                        e = Boss(target_obj, enemy_bullets, all_sprites, speed_mult)
                    else: e = Enemy(target_obj, speed_mult=speed_mult)
                elif level == 20:
                    if enemies_spawned == 0:
                        e = Boss2(target_obj, enemy_bullets, all_sprites, speed_mult)
                    else: e = Enemy(target_obj, speed_mult=speed_mult)
                elif level == 25:
                    if enemies_spawned == 0:
                        e = Boss3(target_obj, enemy_bullets, all_sprites, speed_mult)
                    else: e = Enemy(target_obj, speed_mult=speed_mult)
                elif game_mode == "BOSS_RUSH":
                    if level % 3 == 1: e = Boss(target_obj, enemy_bullets, all_sprites, speed_mult)
                    elif level % 3 == 2: e = Boss2(target_obj, enemy_bullets, all_sprites, speed_mult)
                    else: e = Boss3(target_obj, enemy_bullets, all_sprites, speed_mult)
                    enemies_to_spawn = 1
                elif level >= 10:
                    choice = random.random()
                    if choice < 0.3: e = Enemy(target_obj, speed_mult=speed_mult)
                    elif choice < 0.6: e = SlimeEnemy(target_obj, speed_mult=speed_mult)
                    else: e = ShootingEnemy(target_obj, enemy_bullets, all_sprites, speed_mult=speed_mult)
                elif level >= 5 or (level >= 4 and current_diff == "HARD"):
                    choice = random.random()
                    if choice < 0.5: e = Enemy(target_obj, speed_mult=speed_mult)
                    else: e = SlimeEnemy(target_obj, speed_mult=speed_mult)
                else:
                    e = Enemy(target_obj, speed_mult=speed_mult)
                enemies.add(e); all_sprites.add(e)
                enemies_spawned += 1; last_spawn_time = now
            
            # FIXED WAVE LOGIC
            if enemies_spawned >= enemies_to_spawn and len(enemies) == 0 and not door_active:
                door = Door(player.pos)
                if game_mode == "ASTEROID":
                    door.rect.midbottom = (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 20)
                doors.add(door); all_sprites.add(door)
                door_active = True

            if door_active and (game_mode == "SURVIVAL" or game_mode == "ASTEROID" or game_mode == "BOSS_RUSH") and pygame.sprite.spritecollideany(player, doors):
                if SND_LEVEL_UP: SND_LEVEL_UP.play()
                level += 1
                if game_mode == "SURVIVAL": mission_msg = "Kill every enemy you can"
                elif game_mode == "ASTEROID": mission_msg = "Protect the base from asteroids"
                elif game_mode == "BOSS_RUSH": mission_msg = f"NEXT BOSS: LEVEL {level}"
                mission_timer = now + 2000 # Shorter message display for level up
                if level % 5 == 0:
                    player.lives = min(3, player.lives + 1)
                if game_mode == "ASTEROID":
                    research_progress = 0
                    base_health = min(100, base_health + 20)
                enemies_spawned = 0
                enemies_to_spawn += 3
                door_active = False
                for d in doors: d.kill()
                
            
            # Shooting
            if pygame.mouse.get_pressed()[0]:
                if player.weapon_index == 3: # Railgun special charging logic
                    if not player.is_charging_railgun and not player.is_reloading and player.weapon_ammo[3] > 0:
                        if now - player.last_shot_time > WEAPONS[3]["cooldown"]:
                            player.is_charging_railgun = True
                            player.railgun_charge_start = now
                            if SND_RAILGUN: SND_RAILGUN.play()
                else:
                    wep = WEAPONS[player.weapon_index]
                    if not player.is_reloading and player.weapon_ammo[player.weapon_index] > 0:
                        if now - player.last_shot_time > wep["cooldown"]:
                            if wep["sound"]:
                                wep["sound"].play()
                            screen_shake = wep["shake"]
                            muzzle_flash_timer = 5
                            
                            for i in range(wep["count"]):
                                angle = 90 if game_mode == "ASTEROID" else player.angle
                                offset = (i - (wep["count"]-1)/2) * wep["spread"]
                                
                                # Determine bullet image and rifle trait based on skin
                                bullet_img = wep["bullet_img"]
                                is_rifle_trait = False
                                if player.weapon_index == 0:
                                    if equipped_skin == 3:
                                        bullet_img = RIFLE_BULLET_IMG
                                        is_rifle_trait = True
                                
                                b = Bullet(player.pos, angle + offset, wep["speed"], bullet_img, wep["damage"], 
                                           is_railgun=False, is_rifle=is_rifle_trait)
                                bullets.add(b); all_sprites.add(b)
                            
                            player.weapon_ammo[player.weapon_index] -= 1
                            player.last_shot_time = now
                    elif player.weapon_ammo[player.weapon_index] <= 0:
                        player.start_reload()

            # Railgun timer: Fire exactly 4 seconds after charging starts (Sync with "PUM")
            if player.is_charging_railgun and now - player.railgun_charge_start >= 4000:
                wep = WEAPONS[3]
                screen_shake = wep["shake"]
                muzzle_flash_timer = 15
                angle = 90 if game_mode == "ASTEROID" else player.angle
                # Shoot RIFLE_BULLET neon visual for skin 3 railgun
                b = Bullet(player.pos, angle, wep["speed"], wep["bullet_img"], wep["damage"], is_railgun=True, is_rifle=True)
                bullets.add(b); all_sprites.add(b)
                
                player.is_charging_railgun = False
                player.weapon_ammo[3] -= 1
                # Cooldown now starts AFTER the shot is fired
                player.last_shot_time = now

            all_sprites.update()
            
            if game_mode == "ASTEROID":
                player.angle = 90
                player.image = pygame.transform.rotate(player.base_image, 90)
                player.rect = player.image.get_rect(center=player.pos)
            
            # Damage System: Bullet dies, Enemy takes health damage
            hits = pygame.sprite.groupcollide(bullets, enemies, True, False)
            if hits:
                for bullet, hit_enemies in hits.items():
                    is_rail = getattr(bullet, 'is_railgun', False)
                    for enemy in hit_enemies:
                        enemy.health -= bullet.damage
                        if enemy.health <= 0:
                            if SND_HIT: SND_HIT.play()
                            # Only Railgun gets the Big Explosion
                            exp_imgs = LARGE_EXPLOSION_IMGS if is_rail else SMALL_EXPLOSION_IMGS
                            all_sprites.add(Explosion(enemy.rect.center, exp_imgs))
                            
                            # Railgun Area of Effect
                            if is_rail:
                                screen_shake = 20
                                for other_enemy in enemies:
                                    if pygame.math.Vector2(other_enemy.rect.center).distance_to(enemy.rect.center) < 150:
                                        other_enemy.health -= 5
                                        # Check if secondary enemies died from the shockwave
                                        if other_enemy.health <= 0:
                                            all_sprites.add(Explosion(other_enemy.rect.center, LARGE_EXPLOSION_IMGS))
                                            base_val = getattr(other_enemy, 'coin_value', 0)
                                            coins += int(base_val * diff_settings[current_diff]["coin_mult"])
                                            other_enemy.kill()
                            
                            base_val = getattr(enemy, 'coin_value', 0)
                            coins += int(base_val * diff_settings[current_diff]["coin_mult"])
                            if game_mode == "ASTEROID" and isinstance(enemy, Asteroid):
                                research_progress += 5
                            # Random Powerup Drop (15% chance)
                            if random.random() < 0.15:
                                p_type = random.choice(["LIFE", "AMMO", "RANDOM"])
                                p = PowerUp(enemy.rect.center, p_type)
                                if game_mode == "ASTEROID":
                                    p.speed = 2
                                powerups.add(p); all_sprites.add(p)
                            enemy.kill()

            # Powerup collection
            p_hits = pygame.sprite.spritecollide(player, powerups, True)
            for p in p_hits:
                if p.type == "LIFE":
                    player.lives = min(3, player.lives + 1)
                elif p.type == "AMMO":
                    player.weapon_ammo[player.weapon_index] = WEAPONS[player.weapon_index]["mag_size"]
                    player.is_reloading = False
                elif p.type == "RANDOM":
                    # Launch 4 Railgun bullets in random directions
                    for _ in range(4):
                        rand_angle = random.randint(0, 360)
                        wep = WEAPONS[3]
                        b = Bullet(player.pos, rand_angle, wep["speed"], wep["bullet_img"], wep["damage"], is_railgun=True, is_rifle=True)
                        bullets.add(b); all_sprites.add(b)

            # Enemy Collision Logic
            player_hit = False
            for e in enemies:
                # Player Collision
                if player.rect.colliderect(e.rect):
                    if not isinstance(e, SlimeEnemy) and not player.is_jumping:
                        player_hit = True

            # Bullet Damage
            if pygame.sprite.spritecollideany(player, enemy_bullets):
                player_hit = True
            
            # Boss Hazards (Rocks and Waves)
            for h in all_sprites:
                if isinstance(h, BossHazard):
                    if player.rect.colliderect(h.rect):
                        if h.type == "wave" and player.is_jumping: continue
                        player_hit = True
                        if h.type in ("rock", "asteroid"): h.kill()
                if isinstance(h, Boss3) and h.beam_active:
                    if PrismBeam(h.pos).check_collision(player.rect):
                        player_hit = True

            if player_hit:
                player.lives -= 1
                if player.lives <= 0:
                    if level > best_level:
                        best_level = level
                    save_game(coins, owned_skins, best_level)
                    state = "GAME_OVER"
                else:
                    # Restart the current level
                    mission_timer = now + 3000
                    enemies_spawned = 0
                    enemies_to_spawn = 5 + (level - 1) * 3
                    door_active = False
                    research_progress = 0
                    base_health = 100
                    if game_mode == "BOSS_RUSH": enemies_to_spawn = 1
                    for e in enemies: e.kill()
                    for eb in enemy_bullets: eb.kill()
                    for d in doors: d.kill()
                    for p in powerups: p.kill()
                    player.pos = pygame.math.Vector2(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)

            # Draw Everything with Shake Offset
            temp_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            if game_mode == "SURVIVAL" or game_mode == "BOSS_RUSH":
                temp_surface.fill(current_bg)
                for x in range(0, SCREEN_WIDTH, 50): pygame.draw.line(temp_surface, (45, 45, 45), (x, 0), (x, SCREEN_HEIGHT))
                for y in range(0, SCREEN_HEIGHT, 50): pygame.draw.line(temp_surface, (45, 45, 45), (0, y), (SCREEN_WIDTH, y))
            elif game_mode == "ASTEROID":
                temp_surface.blit(BASE_MAP_IMG, (0, 0))
                temp_surface.blit(PROTECT_IMG, (0, SCREEN_HEIGHT - 150))
            
            # Draw Boss Special Effects
            for e in enemies:
                if isinstance(e, Boss):
                    if e.is_warning:
                        # Pulsing warning circle
                        pulse = int(120 + 10 * math.sin(now * 0.01))
                        pygame.draw.circle(temp_surface, RED, (int(e.pos.x), int(e.pos.y)), pulse, 2)
                    
                    if isinstance(e, Boss):
                        if e.phase == "pre_burst":
                            aim_surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                            pygame.draw.line(aim_surf, (255, 0, 0, 110), e.pos, player.pos, 3)
                            temp_surface.blit(aim_surf, (0,0))
                    if isinstance(e, Boss2):
                        if e.b2_phase == "pre_rock":
                            for tx, ty in e.b2_targets:
                                pygame.draw.line(temp_surface, RED, (tx - 14, ty), (tx + 14, ty), 2)
                                pygame.draw.line(temp_surface, RED, (tx, ty - 14), (tx, ty + 14), 2)
                        elif e.b2_phase == "pre_ring_slam":
                            elapsed = now - e.b2_phase_timer
                            radius = int(20 + 80 * min(1.0, elapsed / 1000))
                            pygame.draw.circle(temp_surface, ORANGE, (int(e.pos.x), int(e.pos.y)), radius, 3)

                    if isinstance(e, Boss3) and e.beam_active:
                        PrismBeam(e.pos).draw(temp_surface)
                    elif isinstance(e, Boss3):
                        if e.phase == "PRE_BEAM":
                            PrismBeam(e.pos).draw_warning(temp_surface)
                            pulse_b = int(100 + 15 * math.sin(now * 0.01))
                            pygame.draw.circle(temp_surface, BLUE, (int(e.pos.x), int(e.pos.y)), pulse_b, 3)
                        elif e.phase == "SPIRAL":
                            pulse_o = int(80 + 10 * math.sin(now * 0.015))
                            pygame.draw.circle(temp_surface, ORANGE, (int(e.pos.x), int(e.pos.y)), pulse_o, 2)
                        elif e.phase == "BURST":
                            # Faded aim line
                            aim_surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                            pygame.draw.line(aim_surf, (255, 0, 0, 80), e.pos, player.pos, 2)
                            temp_surface.blit(aim_surf, (0,0))

                    # Draw Boss Name Tag
                    boss_name = font.render(e.name.upper(), True, RED)
                    name_rect = boss_name.get_rect(centerx=e.rect.centerx, bottom=e.rect.top - 10)
                    bg_rect = name_rect.inflate(10, 4)
                    pygame.draw.rect(temp_surface, (20, 20, 20), bg_rect)
                    pygame.draw.rect(temp_surface, RED, bg_rect, 1)
                    temp_surface.blit(boss_name, name_rect)

            all_sprites.draw(temp_surface)
            
            # Muzzle Flash
            if muzzle_flash_timer > 0:
                pygame.draw.circle(temp_surface, ORANGE, (int(player.pos.x), int(player.pos.y)), 15)
                muzzle_flash_timer -= 1

            screen.blit(temp_surface, render_offset)
            
            # Weapon Selector UI (Squares at the top)
            wep_labels = ["Rifle", "Shotgun", "Sniper"]
            if equipped_skin == 3: wep_labels[2] = "Railgun"
            
            ui_w, ui_h = 100, 40
            padding = 10
            total_ui_w = len(wep_labels) * ui_w + (len(wep_labels) - 1) * padding
            start_x = (SCREEN_WIDTH - total_ui_w) // 2
            
            # Draw weapon buttons at the bottom
            for i, label in enumerate(wep_labels):
                bx = start_x + i * (ui_w + padding)
                by = SCREEN_HEIGHT - 50
                rect = pygame.Rect(bx, by, ui_w, ui_h)
                
                is_active = (player.weapon_index == i)
                if i == 2 and player.weapon_index == 3: is_active = True
                # Draw highlighted box if active, otherwise darker/smaller feel
                box_col = (80, 80, 80) if is_active else (30, 30, 30)
                border_col = YELLOW if is_active else (150, 150, 150)
                border_thickness = 3 if is_active else 1
                
                pygame.draw.rect(screen, box_col, rect, border_radius=8)
                pygame.draw.rect(screen, border_col, rect, border_thickness, border_radius=8)
                
                text_col = WHITE if is_active else (180, 180, 180)
                lbl_surf = font.render(label, True, text_col)
                screen.blit(lbl_surf, (rect.centerx - lbl_surf.get_width()//2, rect.centery - lbl_surf.get_height()//2))
                
                # Hint for keys
                hint = pygame.font.SysFont("Arial", 14).render(str(i+1), True, (200, 200, 200))
                screen.blit(hint, (rect.x + 5, rect.y + 2))

            # Draw Pause Button UI
            pygame.draw.rect(screen, GRAY, pause_btn, border_radius=5)
            pygame.draw.rect(screen, WHITE, pause_btn, 2, border_radius=5)
            pygame.draw.rect(screen, WHITE, (pause_btn.x + 10, pause_btn.y + 8, 5, 18))
            pygame.draw.rect(screen, WHITE, (pause_btn.x + 20, pause_btn.y + 8, 5, 18))

            # Start Level Mission Text
            if now < mission_timer:
                msg_surf = font.render(mission_msg, True, YELLOW)
                screen.blit(msg_surf, (SCREEN_WIDTH//2 - msg_surf.get_width()//2, SCREEN_HEIGHT//2 - 50))

            # HUD
            # Semi-transparent HUD background for visibility
            hud_bg = pygame.Surface((220, 160), pygame.SRCALPHA)
            hud_bg.fill((0, 0, 0, 120))
            screen.blit(hud_bg, (10, 10))

            hud = font.render(f"LEVEL: {level}", True, WHITE)
            screen.blit(hud, (20, 20))
            
            # Draw Lives more visibly
            for i in range(player.lives):
                screen.blit(LIFE_IMG, (20 + i * 35, 55))

            ammo = player.weapon_ammo[player.weapon_index]
            ammo_text = f"{ammo}/{WEAPONS[player.weapon_index]['mag_size']}" if not player.is_reloading else "RELOADING..."
            ammo_surf = font.render(f"AMMO: {ammo_text}", True, WHITE)
            screen.blit(ammo_surf, (20, 95))
            
            coin_hud = font.render(f"COINS: {coins}", True, YELLOW)
            screen.blit(coin_hud, (20, 130))
            
            if game_mode == "ASTEROID":
                # Relocated Base Integrity Panel to the left for better visibility
                bh_panel = pygame.Surface((220, 70), pygame.SRCALPHA)
                bh_panel.fill((0, 0, 0, 160)) # Slightly darker for clarity
                screen.blit(bh_panel, (10, 175))

                # Draw Base Integrity Bar
                pygame.draw.rect(screen, GRAY, (20, 210, 200, 15))
                pygame.draw.rect(screen, BLUE if base_health > 30 else RED, (20, 210, int(200 * (base_health / 100)), 15))
                pygame.draw.rect(screen, WHITE, (20, 210, 200, 15), 1)
                integrity_lbl = font.render(f"BASE: {base_health}%", True, WHITE)
                screen.blit(integrity_lbl, (20, 180))


                
            # Boss Health Bar (UI)
            for e in enemies:
                if isinstance(e, Boss):
                    bar_x, bar_y, bar_w, bar_h = 420, 25, 250, 15
                    pygame.draw.rect(screen, GRAY, (bar_x, bar_y, bar_w, bar_h))
                    bar_col = ORANGE if e.health <= e.max_health // 2 else RED
                    pygame.draw.rect(screen, bar_col, (bar_x, bar_y, int(bar_w * (e.health / e.max_health)), bar_h))
                    pygame.draw.rect(screen, WHITE, (bar_x, bar_y, bar_w, bar_h), 2)
                    b_label = font.render("BOSS HEALTH", True, WHITE)
                    screen.blit(b_label, (bar_x, bar_y - 25))
                    if e.health <= e.max_health // 2:
                        enrage_col = ORANGE if (now // 400) % 2 == 0 else RED
                        enrage_txt = font.render("ENRAGED!", True, enrage_col)
                        screen.blit(enrage_txt, (bar_x + bar_w + 8, bar_y - 5))
                    break
            
            # Draw Lives
            for i in range(player.lives):
                screen.blit(LIFE_IMG, (20 + i * 35, 60))

            # Pulsing red border warning when on last life
            if player.lives == 1:
                danger_alpha = int(60 + 50 * abs(math.sin(now * 0.004)))
                danger_surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                pygame.draw.rect(danger_surf, (255, 0, 0, danger_alpha), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT), 18)
                screen.blit(danger_surf, (0, 0))
            
            # Crosshair
            if game_mode == "ASTEROID":
                mx, my = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2
            else:
                mx, my = pygame.mouse.get_pos()
            pygame.draw.line(screen, RED, (mx-10, my), (mx+10, my), 2)
            pygame.draw.line(screen, RED, (mx, my-10), (mx, my+10), 2)
            pygame.mouse.set_visible(False)

        elif state == "PAUSED":
            # Draw overlay and pause menu
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            screen.blit(overlay, (0, 0))
            pygame.mouse.set_visible(True)
            
            title = font.render("GAME PAUSED", True, YELLOW)
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 100))
            
            # Re-use audio slider logic
            if pygame.mouse.get_pressed()[0]:
                mx, my = pygame.mouse.get_pos()
                if music_slider_rect.inflate(0, 20).collidepoint(mx, my):
                    music_volume = max(0, min(1, (mx - music_slider_rect.x) / music_slider_rect.width))
                    pygame.mixer.music.set_volume(music_volume)
                elif sfx_slider_rect.inflate(0, 20).collidepoint(mx, my):
                    sfx_volume = max(0, min(1, (mx - sfx_slider_rect.x) / sfx_slider_rect.width))
                    if all_sounds:
                        for snd in all_sounds:
                            if snd: snd.set_volume(sfx_volume)
            
            # Draw Sliders
            pygame.draw.rect(screen, GRAY, music_slider_rect)
            pygame.draw.rect(screen, BLUE, (music_slider_rect.x, music_slider_rect.y, music_slider_rect.width * music_volume, music_slider_rect.height))
            screen.blit(font.render(f"Music: {int(music_volume*100)}%", True, WHITE), (music_slider_rect.x, music_slider_rect.y - 30))
            
            pygame.draw.rect(screen, GRAY, sfx_slider_rect)
            pygame.draw.rect(screen, BLUE, (sfx_slider_rect.x, sfx_slider_rect.y, sfx_slider_rect.width * sfx_volume, sfx_slider_rect.height))
            screen.blit(font.render(f"SFX: {int(sfx_volume*100)}%", True, WHITE), (sfx_slider_rect.x, sfx_slider_rect.y - 30))

            # Resume Button
            mx, my = pygame.mouse.get_pos()
            r_btn = resume_btn.inflate(10, 6) if resume_btn.collidepoint(mx, my) else resume_btn
            pygame.draw.rect(screen, GRAY, r_btn, border_radius=10)
            pygame.draw.rect(screen, WHITE, r_btn, 2, border_radius=10)
            res_txt = font.render("RESUME", True, WHITE)
            screen.blit(res_txt, (r_btn.centerx - res_txt.get_width()//2, r_btn.centery - res_txt.get_height()//2))
            
            # Back to Menu Button
            m_btn = menu_btn_pause.inflate(10, 6) if menu_btn_pause.collidepoint(mx, my) else menu_btn_pause
            pygame.draw.rect(screen, GRAY, m_btn, border_radius=10)
            pygame.draw.rect(screen, WHITE, m_btn, 2, border_radius=10)
            menu_txt = font.render("BACK TO MENU", True, WHITE)
            screen.blit(menu_txt, (m_btn.centerx - menu_txt.get_width()//2, m_btn.centery - menu_txt.get_height()//2))
            
        elif state == "GAME_OVER":
            # Dark Overlay
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))
            
            pygame.mouse.set_visible(True)
            title_font = pygame.font.SysFont("Arial", 64, bold=True)
            
            txt = title_font.render("MISSION FAILED", True, RED)
            screen.blit(txt, (SCREEN_WIDTH//2 - txt.get_width()//2, SCREEN_HEIGHT//2 - 100))
            
            score_txt = font.render(f"YOU REACHED LEVEL {level}", True, YELLOW)
            screen.blit(score_txt, (SCREEN_WIDTH//2 - score_txt.get_width()//2, SCREEN_HEIGHT//2))
            
            retry_rect = pygame.Rect(SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 + 60, 200, 50)
            pygame.draw.rect(screen, RED, retry_rect, border_radius=10)
            retry_msg = font.render("BACK TO MENU", True, WHITE)
            screen.blit(retry_msg, (retry_rect.centerx - retry_msg.get_width()//2, retry_rect.centery - retry_msg.get_height()//2))

        pygame.display.flip()
        clock.tick(FPS)
    pygame.display.quit()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()