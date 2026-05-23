import pygame   
import random
import math
running = True
pygame.init()
LARGE = 800
HEIGHT = 600
screen = pygame.display.set_mode((LARGE, HEIGHT))
clock = pygame.time.Clock()
MI_EVENTO_SEGUNDO = pygame.USEREVENT + 1
pygame.time.set_timer(MI_EVENTO_SEGUNDO, 1000)
GRAVEDAD = 0.5
FRICCION = 0.85
circulos = []
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == MI_EVENTO_SEGUNDO:
            radio = random.randint(10,25)
            circulos.append({
                "vx":random.randint(-3,3),
                "vy":0,
                "x":random.randint(radio,LARGE-radio),
                "y":random.randint(200,HEIGHT-radio),
                "color":(random.randint(0,255),random.randint(0,255),random.randint(0,255)),
                "radio":radio
            })
    
    for c in circulos:
        c["vy"] += GRAVEDAD
        c["x"] += c["vx"]
        c["y"] += c["vy"]
        if c["y"] + c["radio"] >= HEIGHT:
              c["y"] = HEIGHT - c["radio"]
              c["vy"] *= -1
        if c["x"] - c["radio"] <= 0 or c["x"] + c["radio"] >= LARGE:
            c["vx"] *= -1
    for i in range(len(circulos)):
        for j in range(i + 1, len(circulos)):
            a = circulos[i]
            b = circulos[j]
            dx = b["x"] - a["x"]
            dy = b["y"] - a["y"]
            distancia = math.sqrt(dx**2 + dy**2)
            if distancia < a["radio"] + b["radio"]:
                a["vx"], b["vx"] = b["vx"], a["vx"]
                a["vy"], b["vy"] = b["vy"], a["vy"]

                overlap = (a["radio"] + b["radio"]) - distancia
                a["x"] -= dx / distancia * overlap / 2
                a["y"] -= dy / distancia * overlap / 2
                b["x"] += dx / distancia * overlap / 2
                b["y"] += dy / distancia * overlap / 2
    screen.fill((100,100,100))
    for c in circulos:
        pygame.draw.circle(screen,c["color"],(int(c["x"]),int(c["y"])),int(c["radio"]))
    pygame.display.update()
    clock.tick(60)
    
pygame.quit()