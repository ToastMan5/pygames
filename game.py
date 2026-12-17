import pygame
class Player: #player class for storing coordinates
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def move(self, direction: str, amount: float):
        """
        :param direction: ("up"/"down"/"left"/"right")
        :param amount: any integer value to move the object by
        :return: object with modified x/y values depending on its direction and amount to move
        :Example:
        >>> player = Player(50,50)
        >>> player.move('up', 5)
        player.x = 50
        player.y = 55
        """
        match direction:
            case "up":
                if (self.y - amount) > 0: # prevents ball from going past the edge
                    self.y -= amount #moves the player
            case "down":
                if (self.y + amount) < screen.get_height()-50:
                    self.y += amount
            case "left":
                if (self.x - amount) > 0:
                    self.x -= amount
            case "right":
                if (self.x + amount) < screen.get_width()-50:
                    self.x += amount


pygame.init() #initialises pygame
window_length, window_height = (pygame.display.get_desktop_sizes()[0])[0], (pygame.display.get_desktop_sizes()[0])[1]
screen = pygame.display.set_mode((window_length, window_height)) #sets the screen to be 900x900px, code should adapt to different resolutions
pygame.display.toggle_fullscreen()
running = True
Clock = pygame.time.Clock() #creates a time object
delta_time = 0.1
player = Player((screen.get_width()/2), (screen.get_height()/2))
rect1 = pygame.Rect((player.x, player.y,50,50))

cat = pygame.image.load('assets/cat.png').convert()
cat = pygame.transform.scale_by(cat, 0.2)
cat.set_colorkey((255,255,255))

while running:

    screen.fill("grey") #clears the screen surface
    pygame.draw.rect(screen, "red", (player.x, player.y,50,50))
    screen.blit(cat)
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #user pressed the x button
            running = False #stop the game loop

    keys = pygame.key.get_pressed() #gets an object containing all keys and whether they are pressed or not (True / False)
    if keys[pygame.K_w]:
        player.move("up", 5*delta_time)
    if keys[pygame.K_s]:
        player.move("down", 5*delta_time)
    if keys[pygame.K_a]:
        player.move("left", 5*delta_time)
    if keys[pygame.K_d]:
        player.move("right", 5*delta_time)
    if keys[pygame.K_l]:
        pygame.display.toggle_fullscreen()
    pygame.display.flip() # updates the screen

    delta_time = Clock.tick(pygame.display.get_current_refresh_rate()) / 10
    #print(f"{player.x=},   {player.y=}") # debugging

pygame.quit()
