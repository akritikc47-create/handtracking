import pygame
import math
import random
import sys

# Initialize Pygame engine basics
pygame.init()

# --- WINDOW CONFIGURATION ---
WIDTH, HEIGHT = 700, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TikTok Full Surface Glowing Heart")
clock = pygame.time.Clock()

# --- TARGET COLOR PALETTE ---
BACKGROUND_COLOR = (4, 4, 12)       # Dark blue/black canvas
TEXT_CORE_COLOR = (120, 220, 255)   # Bright cyan-white text core highlights
GLOW_AURA_COLOR = (0, 90, 255)      # Deep electric neon blue glow layer

# Double alpha blending transparent layers
glow_layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
text_layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

try:
    font = pygame.font.SysFont("Arial", 11, bold=True)
except:
    font = pygame.font.Font(None, 11)

class Particle:
    def __init__(self, word, x, y, order_index, is_outline=False):
        self.word = word
        self.x = x
        self.y = y
        self.order_index = order_index
        self.is_outline = is_outline
        
        self.alpha = 0  # Starts invisible
        self.flicker_phase = random.uniform(0, 2 * math.pi)

# --- GENERATION SETTINGS ---
PHRASES = ["I LOVE YOU", "love me", "LOVE YOU", "Love me"]
particles = []
used_positions = []

CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2 - 30
SCALE_FACTOR = 16.5  # Standardized size matching your monitor window

def distance_check(nx, ny, radius=12):
    for ox, oy in used_positions:
        if math.hypot(nx - ox, ny - oy) < radius:
            return True
    return False

# ==========================================
# PHASE 1: GENERATE SEQUENTIAL OUTLINE
# ==========================================
outline_points_count = 250
for i in range(outline_points_count):
    t = (i / outline_points_count) * (2 * math.pi)
    
    # Classic Heart Curve Formula 
    x_math = 16 * (math.sin(t) ** 3)
    y_math = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
    
    px = int(CENTER_X + x_math * SCALE_FACTOR)
    py = int(CENTER_Y - y_math * SCALE_FACTOR)
    
    if not distance_check(px, py, radius=12):
        used_positions.append((px, py))
        word_pick = PHRASES[len(particles) % len(PHRASES)]
        particles.append(Particle(word_pick, px, py, order_index=len(particles), is_outline=True))

TOTAL_OUTLINE_COUNT = len(particles)

# ==========================================
# PHASE 2: FIXED MATHEMATICAL INTERIOR FILL
# ==========================================
# Dense step rates to completely flood every single gap inside the walls
grid_step_x = 16  
grid_step_y = 11  

interior_particles = []

for ry in range(40, HEIGHT - 40, grid_step_y):
    for rx in range(40, WIDTH - 40, grid_step_x):
        
        # Maps math bounds to correct orientation on Pygame's canvas layout coordinate plane
        mx = (rx - CENTER_X) / SCALE_FACTOR
        my = (CENTER_Y - ry) / SCALE_FACTOR  
        
        # --- FIXED MATHEMTICAL SHAPE FORMULA CHECK ---
        # This formula accurately maps out the inside region bounds of the heart curve
        if (mx**2 + my**2 - 1)**3 - (mx**2) * (my**3) <= 0:
            word_pick = random.choice(PHRASES)
            interior_particles.append((word_pick, rx, ry))

# Randomize the appearance sequence so it blooms organically
random.shuffle(interior_particles)

for idx, (word_pick, rx, ry) in enumerate(interior_particles):
    # Staggers emergence timeline safely right after the outline circuit traces completely
    interior_order = TOTAL_OUTLINE_COUNT + (idx // 6)  
    particles.append(Particle(word_pick, rx, ry, order_index=interior_order, is_outline=False))


# ==========================================
# MULTI-LAYER NEON GLOW RENDERING FUNCTION
# ==========================================
def render_neon_text(glow_surf, text_surf, font_obj, word, x, y, current_alpha):
    txt_core = font_obj.render(word, True, TEXT_CORE_COLOR)
    txt_glow = font_obj.render(word, True, GLOW_AURA_COLOR)
    
    txt_core.set_alpha(current_alpha)
    txt_glow.set_alpha(int(current_alpha * 0.45))
    
    w, h = txt_core.get_size()
    render_x = x - w // 2
    render_y = y - h // 2
    
    # 8-Directional glow bloom
    glow_offsets = [(-3, 0), (3, 0), (0, -3), (0, 3), (-2, -2), (2, 2), (-2, 2), (2, -2)]
    for ox, oy in glow_offsets:
        glow_surf.blit(txt_glow, (render_x + ox, render_y + oy))
        
    text_surf.blit(txt_core, (render_x, render_y))


# ==========================================
# ENGINE TIMELINE LOOP
# ==========================================
frame_timeline = 0

# DRAWING SPEED: 5 frames per outline element (Slower tracing)
TRACE_SPEED_DELAY = 5 

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            running = False

    screen.fill(BACKGROUND_COLOR)
    glow_layer.fill((0, 0, 0, 0))
    text_layer.fill((0, 0, 0, 0))
    
    frame_timeline += 1
    current_outline_progress = frame_timeline // TRACE_SPEED_DELAY

    for p in particles:
        if p.is_outline:
            if current_outline_progress >= p.order_index:
                if p.alpha < 255:
                    p.alpha = min(255, p.alpha + 25)
        else:
            # Fades inside sequentially once the main border path finishes
            if current_outline_progress >= TOTAL_OUTLINE_COUNT:
                if p.alpha < 255:
                    p.alpha = min(255, p.alpha + 6)  # Fluid inner fill fade

        if p.alpha > 0:
            if p.alpha >= 255:
                flicker_multiplier = 0.75 + 0.25 * math.sin(frame_timeline * 0.05 + p.flicker_phase)
            else:
                flicker_multiplier = 1.0
                
            final_alpha = int(p.alpha * flicker_multiplier)
            
            if final_alpha > 0:
                render_neon_text(glow_layer, text_layer, font, p.word, p.x, p.y, final_alpha)

    screen.blit(glow_layer, (0, 0))
    screen.blit(text_layer, (0, 0))
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
