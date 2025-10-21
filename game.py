"""
Stone Clicking Game
A game where players click stones to find the path to the next level.
Includes time limits and special time diamond stones.
"""

import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
GOLD = (255, 215, 0)
CYAN = (0, 255, 255)

# Game Settings
TOTAL_LEVELS = 5
INITIAL_TIME = 20  # seconds (reduced from 30)
TIME_BONUS = 5     # seconds added when clicking time diamond (reduced from 10)


class Particle:
    """Particle for visual effects"""
    
    def __init__(self, x, y, color, velocity_x, velocity_y):
        self.x = x
        self.y = y
        self.color = color
        self.vx = velocity_x
        self.vy = velocity_y
        self.lifetime = 60  # frames
        self.size = random.randint(3, 8)
        
    def update(self):
        """Update particle position and lifetime"""
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.2  # gravity
        self.lifetime -= 1
        
    def draw(self, screen):
        """Draw particle"""
        if self.lifetime > 0:
            alpha = int((self.lifetime / 60) * 255)
            color_with_alpha = self.color + (alpha,)
            s = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(s, color_with_alpha, (self.size, self.size), self.size)
            screen.blit(s, (int(self.x - self.size), int(self.y - self.size)))
    
    def is_dead(self):
        """Check if particle should be removed"""
        return self.lifetime <= 0


class Stone:
    """Represents a clickable stone in the game"""
    
    def __init__(self, x, y, stone_type='normal'):
        self.x = x
        self.y = y
        self.radius = random.randint(20, 40)
        self.type = stone_type  # 'normal', 'correct', 'time_diamond'
        self.clicked = False
        self.color = GRAY  # All stones look the same!
        
    def draw(self, screen):
        """Draw the stone on screen"""
        if not self.clicked:
            pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)
            pygame.draw.circle(screen, BLACK, (self.x, self.y), self.radius, 2)
    
    def is_clicked(self, mouse_pos):
        """Check if this stone was clicked"""
        if self.clicked:
            return False
        
        distance = ((mouse_pos[0] - self.x) ** 2 + (mouse_pos[1] - self.y) ** 2) ** 0.5
        return distance <= self.radius


class Game:
    """Main game class"""
    
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Stone Clicking Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        self.current_level = 1
        self.time_remaining = INITIAL_TIME
        self.last_tick = pygame.time.get_ticks()
        self.game_state = 'playing'  # 'playing', 'level_complete', 'game_over', 'game_won'
        
        self.stones = []
        self.particles = []  # For special effects
        self.generate_level()
    
    def generate_level(self):
        """Generate stones for the current level"""
        self.stones = []
        num_stones = 10 + (self.current_level * 3)  # More stones each level
        
        # Add one correct stone
        correct_stone = Stone(
            random.randint(50, SCREEN_WIDTH - 50),
            random.randint(100, SCREEN_HEIGHT - 50),
            'correct'
        )
        self.stones.append(correct_stone)
        
        # Add 1-2 time diamond stones
        num_diamonds = min(2, self.current_level)
        for _ in range(num_diamonds):
            diamond = Stone(
                random.randint(50, SCREEN_WIDTH - 50),
                random.randint(100, SCREEN_HEIGHT - 50),
                'time_diamond'
            )
            self.stones.append(diamond)
        
        # Add normal stones
        for _ in range(num_stones - num_diamonds - 1):
            stone = Stone(
                random.randint(50, SCREEN_WIDTH - 50),
                random.randint(100, SCREEN_HEIGHT - 50),
                'normal'
            )
            self.stones.append(stone)
    
    def update(self):
        """Update game state"""
        if self.game_state == 'playing':
            # Update timer
            current_time = pygame.time.get_ticks()
            if current_time - self.last_tick >= 1000:
                self.time_remaining -= 1
                self.last_tick = current_time
                
                if self.time_remaining <= 0:
                    self.game_state = 'game_over'
        
        # Update particles
        for particle in self.particles[:]:
            particle.update()
            if particle.is_dead():
                self.particles.remove(particle)
    
    def create_particle_burst(self, x, y, color, count=20):
        """Create a burst of particles at the specified location"""
        for _ in range(count):
            angle = random.uniform(0, 2 * 3.14159)
            speed = random.uniform(2, 8)
            vx = speed * random.uniform(-1, 1)
            vy = speed * random.uniform(-3, -1)
            self.particles.append(Particle(x, y, color, vx, vy))
    
    def handle_click(self, mouse_pos):
        """Handle mouse click on stones"""
        if self.game_state != 'playing':
            return
        
        for stone in self.stones:
            if stone.is_clicked(mouse_pos):
                stone.clicked = True
                
                if stone.type == 'correct':
                    # Found the correct stone - create green particle burst!
                    self.create_particle_burst(stone.x, stone.y, GREEN, 30)
                    
                    # Flash effect
                    pygame.time.wait(100)
                    
                    # Advance to next level
                    if self.current_level < TOTAL_LEVELS:
                        self.current_level += 1
                        self.time_remaining += 10  # Bonus time for completing level (reduced from 15)
                        self.generate_level()
                        self.game_state = 'playing'
                    else:
                        # Won the game!
                        self.game_state = 'game_won'
                
                elif stone.type == 'time_diamond':
                    # Add bonus time - create cyan/gold particle burst!
                    self.create_particle_burst(stone.x, stone.y, CYAN, 25)
                    self.create_particle_burst(stone.x, stone.y, GOLD, 15)
                    
                    # Add time
                    self.time_remaining += TIME_BONUS
                
                break
    
    def draw(self):
        """Draw game elements"""
        self.screen.fill(WHITE)
        
        # Draw ground effect
        pygame.draw.rect(self.screen, (139, 69, 19), (0, SCREEN_HEIGHT - 100, SCREEN_WIDTH, 100))
        
        # Draw stones
        for stone in self.stones:
            stone.draw(self.screen)
        
        # Draw particles (special effects)
        for particle in self.particles:
            particle.draw(self.screen)
        
        # Draw UI
        level_text = self.font.render(f"Level: {self.current_level}/{TOTAL_LEVELS}", True, BLACK)
        self.screen.blit(level_text, (10, 10))
        
        time_color = RED if self.time_remaining <= 10 else BLACK
        time_text = self.font.render(f"Time: {self.time_remaining}s", True, time_color)
        self.screen.blit(time_text, (SCREEN_WIDTH - 200, 10))
        
        # Draw instructions
        instruction = self.small_font.render("Find the correct stone to advance!", True, BLUE)
        self.screen.blit(instruction, (SCREEN_WIDTH // 2 - 150, 10))
        
        hint = self.small_font.render("Some stones have special powers...", True, (100, 100, 100))
        self.screen.blit(hint, (SCREEN_WIDTH // 2 - 130, 40))
        
        # Draw game state messages
        if self.game_state == 'game_over':
            self._draw_game_over()
        elif self.game_state == 'game_won':
            self._draw_game_won()
    
    def _draw_game_over(self):
        """Draw game over screen"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.font.render("GAME OVER!", True, RED)
        level_text = self.small_font.render(f"You reached Level {self.current_level}", True, WHITE)
        restart_text = self.small_font.render("Press SPACE to restart or ESC to quit", True, WHITE)
        
        self.screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 60))
        self.screen.blit(level_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 10))
        self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - 200, SCREEN_HEIGHT // 2 + 40))
    
    def _draw_game_won(self):
        """Draw victory screen"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(GOLD)
        self.screen.blit(overlay, (0, 0))
        
        win_text = self.font.render("CONGRATULATIONS!", True, GREEN)
        complete_text = self.small_font.render("You completed all levels!", True, BLACK)
        restart_text = self.small_font.render("Press SPACE to play again or ESC to quit", True, BLACK)
        
        self.screen.blit(win_text, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 - 60))
        self.screen.blit(complete_text, (SCREEN_WIDTH // 2 - 120, SCREEN_HEIGHT // 2 - 10))
        self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - 200, SCREEN_HEIGHT // 2 + 40))
    
    def reset(self):
        """Reset game to initial state"""
        self.current_level = 1
        self.time_remaining = INITIAL_TIME
        self.last_tick = pygame.time.get_ticks()
        self.game_state = 'playing'
        self.particles = []
        self.generate_level()
    
    def run(self):
        """Main game loop"""
        running = True
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        self.handle_click(event.pos)
                
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_SPACE:
                        if self.game_state in ['game_over', 'game_won']:
                            self.reset()
            
            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()


def main():
    """Entry point for the game"""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
