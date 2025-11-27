import pygame
import random


PRETO = (0, 0, 0)
VERDE = (0, 255, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)


LARGURA = 400
ALTURA = 500

pygame.init()
relogio = pygame.time.Clock()


def reiniciar():
    return pygame.Rect(180, 420, 40, 40), [], 0, False


janela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Desvie dos Blocos!")


jogador, blocos, contador, game_over = reiniciar()

rodando = True

while rodando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        
  
        if game_over and evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_RETURN:  
                jogador, blocos, contador, game_over = reiniciar()

    if not game_over:

        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            jogador.x -= 6
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            jogador.x += 6
        if teclas[pygame.K_UP] or teclas[pygame.K_w]:
            jogador.y -= 6
        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
            jogador.y += 6


        jogador.x = max(0, min(LARGURA - jogador.width, jogador.x))
        jogador.y = max(0, min(ALTURA - jogador.height, jogador.y))


        contador += 1
        if contador > 25:
            contador = 0
            x = random.randint(0, LARGURA - 20)
            blocos.append(pygame.Rect(x, -20, 20, 20))


        for bloco in blocos[:]:
            bloco.y += 4


            if bloco.y > ALTURA:
                blocos.remove(bloco)


            if jogador.colliderect(bloco):
                game_over = True


    janela.fill(PRETO)


    pygame.draw.rect(janela, VERDE, jogador)


    for bloco in blocos:
        pygame.draw.rect(janela, BRANCO, bloco)

 
    if game_over:
        fonte = pygame.font.Font(None, 50)
        texto = fonte.render("GAME OVER", True, VERMELHO)
        janela.blit(texto, (110, 220))

        fonte2 = pygame.font.Font(None, 30)
        texto2 = fonte2.render("Pressione ENTER para reiniciar", True, BRANCO)
        janela.blit(texto2, (60, 270))

    pygame.display.update()
    relogio.tick(40)

pygame.quit()
