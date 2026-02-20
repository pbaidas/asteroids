import pygame, sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    #initialize game instance and screen
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    #create groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    #assign groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)



    #create objects
    player_ship = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    big_rocks = AsteroidField()

    #initialize game clock
    game_clock = pygame.time.Clock()
    dt = 0
    
    #game play loop
    while True:
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")
        updatable.update(dt)


        for rock in asteroids:
            for shot in shots:
                if shot.collides_with(rock):
                    log_event("asteroid_shot")
                    rock.split()
                    shot.kill()

            if player_ship.collides_with(rock):
                log_event("player_hit")
                print("Game over!")
                sys.exit()


        for object in drawable:
            object.draw(screen)

        pygame.display.flip() 

        dt = game_clock.tick(60) * .001
        

if __name__ == "__main__":
    main()

