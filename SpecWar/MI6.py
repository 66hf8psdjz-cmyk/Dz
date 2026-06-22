import pygame

pygame.init()

win_x = 1024
win_y = 720
window = pygame.display.set_mode((win_x, win_y))
pygame.display.set_caption("НЕГРЫ ОТТАКУЮТ")

try:
    background = pygame.image.load("background.png")
    background = pygame.transform.scale(background, (win_x, win_y))
except:
    background = None
    print("Файл background.png не найден, будет чёрный фон.")

try:
    ship_img = pygame.image.load("ship-enemy.png")
    ship_img = pygame.transform.scale(ship_img, (64, 64))
    print("Корабль загружен из ship-enemy.png")
except:
    ship_img = None
    print("ship-enemy.png не найден, корабль будет зелёным квадратом.")

ship_x, ship_y = 100, win_y // 2 - 32
enemy_x, enemy_y = win_x - 164, win_y // 2 - 32
speed = 5

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w or event.key == pygame.K_UP:
                print("Нажата W/Вверх")
                ship_y -= speed
            if event.key == pygame.K_s or event.key == pygame.K_DOWN:
                print("Нажата S/Вниз")
                ship_y += speed
            if event.key == pygame.K_a or event.key == pygame.K_LEFT:
                print("Нажата A/Влево")
                ship_x -= speed
            if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                print("Нажата D/Вправо")
                ship_x += speed

            ship_x = max(0, min(win_x - 64, ship_x))
            ship_y = max(0, min(win_y - 64, ship_y))

            if event.key == pygame.K_x:
                print("Нажата X")
            if event.key == pygame.K_SPACE:
                print("Пробел")
            if event.key == pygame.K_RETURN:
                print("Enter")
            if event.key == pygame.K_ESCAPE:
                print("Escape")
            if event.key == pygame.K_TAB:
                print("Tab")
            if event.key == pygame.K_BACKSPACE:
                print("Backspace")
    if background:
        window.blit(background, (0, 0))
    else:
        window.fill((0, 0, 0))
    if ship_img:
        window.blit(ship_img, (ship_x, ship_y))
    else:
        pygame.draw.rect(window, (0, 255, 0), (ship_x, ship_y, 64, 64))  # зелёный квадрат

    pygame.draw.rect(window, (255, 0, 0), (enemy_x, enemy_y, 64, 64))

    pygame.display.update()

pygame.quit()